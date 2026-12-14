#!/usr/bin/env python3
"""
Bawls decoy sensor.

A low-interaction HTTP honeypot. It serves a static decoy site (a theme; the
owner picks one in the console) and plausible bait pages at the paths scanners
probe, filled in with the site's own name and host. It records everything a
client sends, classifies the request, and ships it to the Bawls ingest API as a
`honeypot_http` event over the same batch/flush path the UFW sensor uses.

Low interaction by design: every response is static bytes read from the decoy
site or a built-in fallback. Nothing a client sends is executed, proxied, or
reflected. Request bodies are read up to a cap, and secret-looking form fields
are stored only if they appear in a bundled common-password list; anything else
is masked to its length and a keyed fingerprint (so repeats can be counted).
The same masking covers the body, the query string and secret headers.

Config (environment):
    TRIPWIRE_URL         ingest base URL      (default http://127.0.0.1:9119)
    TRIPWIRE_TOKEN       sensor ingest token  (required)
    DECOY_LISTEN         host:port to bind    (default 127.0.0.1:8088)
    DECOY_THEME_DIR      the installer's theme (default <this dir>/themes/bawls-inc)
    DECOY_SITE_NAME      the installer's site name, for themes that need one (default none)
    DECOY_SITE_FILE      the console's site choices, followed live (default storage/app/decoy/site.json)
    DECOY_PASSWORDS      common-password list (default <this dir>/common_passwords.txt)
    DECOY_TRUSTED_PROXY  peer allowed to set X-Forwarded-For (default 127.0.0.1)
    DECOY_FLAKE_RATE     chance a flaky page 503s, 0..1       (default 0)
    DECOY_MAX_PER_MIN    stored events per source IP / minute (default 120)
    DECOY_BROWSER_CHECK_FLAG  flag file enabling /browser-check (default storage/app/decoy/…)

Usage:
    decoy_sensor.py                    serve until stopped (SIGTERM flushes the batch)
    decoy_sensor.py --check-theme DIR  exit 0 if the decoy could serve this theme
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import html
import json
import math
import os
import random
import re
import signal
import sys
import threading
import time
import urllib.parse
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from outbox import Outbox, RateCap, env_int, is_ip, make_event
from signatures import SECRET_FIELD_RE, classify, is_cross_site, is_login_attempt

FLUSH_SECONDS = 5.0       # ship partial batches at least this often
BODY_READ_CAP = 16384     # bytes read from a request body, hard stop
BODY_EXCERPT_CAP = 4096   # chars of (masked) body kept in the event
HEADER_VALUE_CAP = 512    # chars kept per header value
HEADER_NAME_CAP = 64      # chars kept per header name
HEADERS_TOTAL_CAP = 8192  # chars of header names + values kept per request
MAX_HEADERS = 40          # headers kept per request
FAKE_SERVER = "Apache/2.4.41 (Ubuntu)"   # a plausible banner for the decoy

# A request the web server itself refused (a path climbing above the root)
# never reaches the decoy as it was sent. The server's 400 page is this route
# instead, with the original request line in this header (deploy/templates).
REFUSED_PATH = "/__refused"
REFUSED_HEADER = "X-Bawls-Refused"
REFUSED_PAGE = (
    b'<!DOCTYPE HTML PUBLIC "-//IETF//DTD HTML 2.0//EN">\n<html><head>\n<title>400 Bad Request</title>\n'
    b"</head><body>\n<h1>Bad Request</h1>\n<p>Your browser sent a request that this server could not "
    b"understand.<br />\n</p>\n</body></html>\n"
)
REFUSED_SELF_CHECK = b"bawls: refused request received\n"   # what the installer's health check looks for

# Served content types by file extension; anything else is HTML.
CONTENT_TYPES = {
    ".txt": "text/plain; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".avif": "image/avif",
    ".woff": "font/woff",
    ".woff2": "font/woff2",
    ".ttf": "font/ttf",
    ".otf": "font/otf",
}

# Real static assets (css/js/images/fonts) under the site dir are served as-is
# and NOT recorded — a browser pulls many per page view and they are just noise.
ASSET_EXTS = set(CONTENT_TYPES) - {".txt", ".xml", ".json"}

# A theme links its assets with a version query (/assets/site.css?v=<hash>), so
# a versioned URL never changes and browsers may keep it for a year without
# asking again, even on reload (Firefox re-checks on reload unless "immutable").
# That is what stops a refresh from showing the page before its stylesheet.
VERSIONED_ASSET_CACHE = "public, max-age=31536000, immutable"


def asset_cache_control(query: str) -> str | None:
    """Cache-Control for a static asset: long-lived only when the URL is versioned."""
    return VERSIONED_ASSET_CACHE if query else None


HOST_RE = re.compile(r"[A-Za-z0-9.-]{1,253}(:[0-9]{1,5})?")


def origin_host(host_header: str, fallback: str) -> str:
    """The host (and port) the visitor asked for, or the server's address when
    the Host header isn't a plain hostname. IPv6 comes bracketed, URL-ready."""
    host = host_header.strip()
    if HOST_RE.fullmatch(host):
        return host
    return f"[{fallback}]" if ":" in fallback else fallback


def visitor_host(host_header: str, fallback: str, domain: str = "") -> str:
    """The hostname a page or bait file names itself by: the one the visitor
    asked for, without a port. A visitor who came by IP address gets the
    site's configured domain if it has one, else that address."""
    host = host_header.strip()
    name = host.rsplit(":", 1)[0] if HOST_RE.fullmatch(host) else ""
    if name and not is_ip(name):
        return name.lower()
    return domain or name or fallback


# --------------------------------------------------------------------------
# Fill-ins: what a page or bait file says where a real one would name itself
# --------------------------------------------------------------------------
#
# Theme pages and bait files say {{site_name}}, {{host}} and the like; the
# decoy fills them in as it serves them, from the site the owner set up in the
# console. So no two installs serve the same bait, and the bait agrees with the
# site around it. Values that look like secrets (keys, passwords) are made up
# per install from the decoy's own token: stable for one install, different on
# the next, and never stored anywhere. They are duds. Assembling them only when
# served also keeps every secret-shaped string out of the repository, where
# GitHub's push protection and every key-scraper would take a fake for a leak.

FILL_IN_RE = re.compile(rb"\{\{([a-z_]+)\}\}")
# What a theme page may say. The made-up secrets are for bait only, so a theme
# (an uploaded one included) can't pull them into a page.
PAGE_FILL_INS = frozenset({"site_name", "host", "origin", "year"})
# Pages of these types are filled in; assets (CSS, JS, images) are served as
# they are, since they're cached as immutable.
FILLED_PAGE_TYPES = (".html", ".htm", ".txt", ".xml")

# Words a company name ends with that a developer would leave out of a
# database name ("Acme Widgets LLC" -> acme_prod).
COMPANY_SUFFIXES = frozenset({"inc", "llc", "ltd", "co", "corp", "corporation", "company", "group",
                              "gmbh", "plc", "pllc", "llp", "lp", "pc"})
PASSWORD_WORDS = ("Harbor", "Falcon", "Summit", "Maple", "Copper", "Orchard", "Granite", "Willow",
                  "Beacon", "Cobalt", "Juniper", "Marble", "Redwood", "Sparrow", "Timber", "Velvet")
BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
ALNUM_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
# The start of every unencrypted OpenSSH ed25519 key ("openssh-key-v1", no cipher).
SSH_KEY_HEAD = "b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAAAMwAAAAtzc2gtZW"


def bait_key(token: str) -> bytes:
    """The per-install key every made-up bait value is derived from."""
    return hashlib.sha256(b"decoy bait\0" + token.encode()).digest()


def _derive(key: bytes, label: str, size: int) -> bytes:
    out, counter = b"", 0
    while len(out) < size:
        out += hmac.new(key, f"{label}\0{counter}".encode(), hashlib.sha256).digest()
        counter += 1
    return out[:size]


def _pick(key: bytes, label: str, options: tuple[str, ...]) -> str:
    return options[int.from_bytes(_derive(key, label, 4), "big") % len(options)]


def _chars(key: bytes, label: str, alphabet: str, size: int) -> str:
    return "".join(alphabet[byte % len(alphabet)] for byte in _derive(key, label, size))


def site_slug(name: str) -> str:
    """The short name a developer would use in a database or folder name."""
    words = [word for word in re.findall(r"[a-z0-9]+", name.lower()) if word not in COMPANY_SUFFIXES]
    if not words:
        return ""
    slug = words[0] if len(words[0]) >= 4 or len(words) == 1 else words[0] + words[1]
    return slug[:20]


def site_fill_ins(name: str, key: bytes) -> dict[str, str]:
    """The fill-ins that depend only on the site's name and this install."""
    slug = site_slug(name) or _pick(key, "slug", ("app", "web", "portal", "main", "site", "cms"))
    n = int.from_bytes(_derive(key, "host-number", 2), "big")

    def password(label: str) -> str:
        """A word, a symbol and a year or two digits: what people really pick."""
        digits = int.from_bytes(_derive(key, label + "-digits", 2), "big")
        tail = str(2016 + digits % 9) if digits % 2 else str(digits % 90 + 10)
        return _pick(key, label, PASSWORD_WORDS) + _pick(key, label + "-mark", ("!", "@", "#", "$", "_")) + tail

    ssh_random = _chars(key, "ssh", BASE64_CHARS, 70 * 5 + 24)
    return {
        "site_name": name,
        "app_name": name or "Laravel",
        "slug": slug,
        "db_name": slug + "_" + _pick(key, "db-suffix", ("prod", "production", "live", "db")),
        "db_user": slug + "_" + _pick(key, "user-suffix", ("app", "user", "web")),
        "db_password": password("db_password"),
        "wp_password": password("wp_password"),
        "deploy_password": password("deploy_password"),
        "server_name": _pick(key, "server", (
            f"ip-172-31-{n % 64}-{n % 251 + 2}", f"web{n % 9 + 1:02d}", f"{slug}-prod-{n % 4 + 1}",
            f"prod-web-{n % 6 + 1}", f"vps{n % 9000 + 1000}")),
        "aws_key_id": "AKIA" + _chars(key, "aws-id", "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567", 16),
        "aws_secret": _chars(key, "aws-secret", BASE64_CHARS, 40),
        "aws_region": _pick(key, "aws-region", ("us-east-1", "us-east-2", "us-west-2", "eu-west-1", "eu-central-1")),
        "stripe_key": "sk" + "_live_" + _chars(key, "stripe", ALNUM_CHARS, 24),
        "app_key": "base64:" + base64.b64encode(_derive(key, "app-key", 32)).decode(),
        "ssh_key_body": "\n".join(
            [SSH_KEY_HEAD] + [ssh_random[i:i + 70] for i in range(0, len(ssh_random), 70)]),
    }


def _escape_for(filename: str):
    """How a value is written into a file of this type."""
    suffix = Path(filename).suffix.lower()
    if suffix in (".html", ".htm", ".xml", ".svg"):
        return lambda value: html.escape(value, quote=True)
    if suffix == ".json":
        return lambda value: json.dumps(value)[1:-1]
    return lambda value: value


def fill(payload: bytes, values: dict[str, str], filename: str) -> bytes:
    """Fill in every {{name}} that values knows, escaped for the file's type.
    Anything else in braces (a template an uploaded site carries) is left alone."""
    if b"{{" not in payload:
        return payload
    escape = _escape_for(filename)

    def swap(match: re.Match[bytes]) -> bytes:
        name = match.group(1).decode()
        return escape(values[name]).encode() if name in values else match.group(0)

    return FILL_IN_RE.sub(swap, payload)


def content_type_for(filename: str) -> str:
    return CONTENT_TYPES.get(Path(filename).suffix.lower(), "text/html; charset=utf-8")


SENSOR_DIR = Path(__file__).parent
DEFAULT_THEME_DIR = SENSOR_DIR / "themes" / "bawls-inc"
BAIT_DIR = SENSOR_DIR / "bait"   # theme-independent: bait pages keep one look whatever the decoy site's theme


@dataclass(frozen=True)
class Theme:
    """
    A decoy site: a folder of static pages plus theme.json, which maps clean
    request paths to files, names the pages that sometimes 503, and the
    not-found / unavailable pages. Optional "logins" maps the path a theme's
    sign-in form posts to -> the page a POST there gets (a failed sign-in);
    those POSTs are login attempts. Bait lives in BAIT_DIR, not in the theme.
    """
    root: Path
    name: str
    pages: dict[str, str]
    flaky: frozenset[str]
    not_found: str
    unavailable: str
    logins: dict[str, str] = field(default_factory=dict)
    # A theme that is one particular company (Bawls Inc.) names itself; any
    # other takes the name the owner gives the site, and one that says
    # {{site_name}} (named) isn't served until the site has a name.
    fixed_name: str = ""
    named: bool = False
    # Password fields its forms name in a way SECRET_FIELD_RE can't tell (an
    # uploaded site's "pw"): masked like any other secret.
    secret_fields: frozenset[str] = frozenset()


# What load_theme, read_site and serving_name raise for a theme or site that
# can't be served.
THEME_ERRORS = (OSError, ValueError, KeyError, TypeError)


def load_theme(root: Path) -> Theme:
    """Read and validate a theme. Raises ValueError if it is incomplete or a file escapes it."""
    root = Path(root).resolve()
    data = json.loads((root / "theme.json").read_text(encoding="utf-8"))
    theme = Theme(
        root=root,
        name=str(data.get("name", root.name)),
        pages={str(k): str(v) for k, v in dict(data["pages"]).items()},
        flaky=frozenset(data.get("flaky", [])),
        not_found=str(data["not_found"]),
        unavailable=str(data["unavailable"]),
        logins={str(k): str(v) for k, v in dict(data.get("logins", {})).items()},
        fixed_name=str(data.get("fixed_name", "")),
        named=data.get("named", False) is True,
        secret_fields=frozenset(str(name) for name in data.get("secret_fields", [])),
    )
    for filename in [*theme.pages.values(), *theme.logins.values(), theme.not_found, theme.unavailable]:
        candidate = (root / filename).resolve()
        if root not in candidate.parents or not candidate.is_file():
            raise ValueError(f"theme {theme.name!r}: missing or outside the theme: {filename}")
    if (set(theme.pages) | set(theme.logins)) & set(BAIT_PAGES):
        raise ValueError(f"theme {theme.name!r}: pages collide with bait paths")
    return theme


# --------------------------------------------------------------------------
# The site: which theme the decoy serves, and what the site calls itself
# --------------------------------------------------------------------------
#
# The console writes these choices to storage/app/decoy/site.json, the one
# folder of the app the sandboxed decoy can read. The decoy notices a change
# within SITE_RECHECK_SECONDS and switches without a restart. With no file, it
# serves the installer's theme (DECOY_THEME_DIR) under no particular name.

SITE_RECHECK_SECONDS = 2.0
UPLOAD_PREFIX = "upload:"   # a site the owner uploaded, kept in themes/ beside site.json
THEME_NAME_RE = re.compile(r"[a-z0-9][a-z0-9_-]{0,39}")
# The same rules the console applies.
SITE_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9 &.,'-]{1,59}")
DOMAIN_RE = re.compile(r"(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")


@dataclass(frozen=True)
class Site:
    """The owner's choices. An empty field means "not set"."""
    theme: str = ""
    name: str = ""
    domain: str = ""


def kept(value: object, pattern: re.Pattern[str]) -> str:
    """The value, trimmed, if it follows the console's rules; else nothing."""
    value = value.strip() if isinstance(value, str) else ""
    return value if pattern.fullmatch(value) else ""


def read_site(path: Path) -> Site:
    """Read site.json. Raises (OSError, ValueError) if it can't be read or
    names a theme that can't be; a name or domain that breaks the console's
    rules is ignored rather than served."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("site.json is not an object")
    theme = data.get("theme") or ""
    if not isinstance(theme, str) or (theme and not THEME_NAME_RE.fullmatch(theme.removeprefix(UPLOAD_PREFIX))):
        raise ValueError(f"site.json names no theme bawls can serve: {theme!r}")

    domain = data.get("domain")
    return Site(theme=theme, name=kept(data.get("name"), SITE_NAME_RE),
                domain=kept(domain.lower() if isinstance(domain, str) else None, DOMAIN_RE))



def serving_name(theme: Theme, chosen: str) -> str:
    """The name a site goes by: a theme that is one company keeps its own, and
    a theme that names the site won't be served without one."""
    name = theme.fixed_name or chosen
    if theme.named and not name:
        raise ValueError(f"theme {theme.name!r} needs a site name")
    return name


def theme_dir_for(site: Site, fallback: Path, uploads: Path) -> Path:
    """Where the site's theme lives: an uploaded site, a built-in theme, or,
    when the site names none, the installer's (DECOY_THEME_DIR)."""
    if not site.theme:
        return fallback
    if site.theme.startswith(UPLOAD_PREFIX):
        return uploads / site.theme[len(UPLOAD_PREFIX):]
    return SENSOR_DIR / "themes" / site.theme


# Bait: paths scanners probe. Never linked from the site. (path -> file, status).
BAIT_PAGES = {
    "/wp-login.php": ("wp-login.html", 200),
    "/wp-admin": ("wp-login.html", 200),
    "/wp-admin/": ("wp-login.html", 200),
    "/xmlrpc.php": ("xmlrpc.txt", 200),
    "/phpmyadmin/": ("phpmyadmin.html", 200),
    "/phpmyadmin": ("phpmyadmin.html", 200),
    "/phpmyadmin/index.php": ("phpmyadmin.html", 200),
    "/pma/": ("phpmyadmin.html", 200),
    "/pma/index.php": ("phpmyadmin.html", 200),
    "/administrator/": ("admin-login.html", 200),
    "/administrator/index.php": ("admin-login.html", 200),
    "/user/login": ("admin-login.html", 200),
    "/admin": ("admin-login.html", 200),
    "/admin/": ("admin-login.html", 200),
    "/login": ("admin-login.html", 200),
    "/.env": ("dotenv.txt", 200),
    "/.git/config": ("gitconfig.txt", 200),
    "/.git/HEAD": ("git-head.txt", 200),
    "/wp-config.php.bak": ("wp-config-bak.txt", 200),
    "/wp-config.php~": ("wp-config-bak.txt", 200),
    "/.aws/credentials": ("aws-credentials.txt", 200),
    "/.ssh/id_rsa": ("id-rsa.txt", 200),
    "/.vscode/sftp.json": ("vscode-sftp.json", 200),
    "/config.json": ("config-json.json", 200),
    "/actuator/env": ("actuator-env.json", 200),
    "/actuator/health": ("actuator-health.json", 200),
    "/phpinfo.php": ("phpinfo.html", 200),
    "/vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php": ("eval-stdin.txt", 200),
    "/server-status": ("server-status.html", 200),
}

def client_ip(peer_ip: str, forwarded_for: str | None, trusted_proxy: str) -> str:
    """
    The source IP to record.

    Only honours X-Forwarded-For when the socket peer is the trusted reverse
    proxy, and then takes the right-most valid address — the one the proxy
    itself appended — so a client-forged left-hand value cannot win.
    """
    if peer_ip == trusted_proxy and forwarded_for:
        for candidate in reversed([part.strip() for part in forwarded_for.split(",")]):
            if is_ip(candidate):
                return candidate
    return peer_ip


def http_fingerprint(method: str, http_version: str, header_names: list[str],
                     accept: str, accept_encoding: str, accept_language: str) -> str:
    """
    A stable passive fingerprint of the request's *shape*.

    Built from the method, HTTP version, the order of the header names, and the
    Accept profile — all of which differ between real browsers and tools (curl,
    sqlmap, nikto, Go clients) regardless of the User-Agent they claim. No
    JavaScript and nothing the client didn't send on its own.
    """
    basis = "|".join([
        method,
        http_version,
        ",".join(name.lower() for name in header_names),
        accept or "",
        accept_encoding or "",
        accept_language or "",
    ])
    return hashlib.sha1(basis.encode("utf-8", "replace")).hexdigest()[:16]


def resolve_route(path: str, theme: Theme, method: str = "GET") -> tuple[int, str, str]:
    """
    Map a request to (status, filename, kind) without touching the disk.
    kind is one of: page (theme file), bait (BAIT_DIR file), error (theme
    file). An unknown path gets the theme's 404, the way a real site answers.
    A POST to one of the theme's sign-in paths gets its failed-sign-in page.
    """
    if method == "POST" and path in theme.logins:
        return (200, theme.logins[path], "page")
    if path in theme.pages:
        return (200, theme.pages[path], "page")
    if path in BAIT_PAGES:
        filename, status = BAIT_PAGES[path]
        return (status, filename, "bait")
    return (404, theme.not_found, "error")


def parse_form(body: bytes, content_type: str) -> dict[str, str]:
    """Best-effort form parse of a urlencoded body. Never raises."""
    if "application/x-www-form-urlencoded" not in (content_type or "").lower():
        return {}
    try:
        parsed = urllib.parse.parse_qs(body.decode("utf-8", "replace"), keep_blank_values=True)
        return {key: values[0] for key, values in parsed.items()}
    except Exception:
        return {}


def password_key(token: str) -> bytes:
    """
    The key for password fingerprints, derived from the decoy's own secret
    token. The console keeps only a hash of that token, so its database alone
    can't test a fingerprint against a wordlist.
    """
    return hashlib.sha256(b"bawls password fingerprint\0" + token.encode()).digest()


def password_fingerprint(value: str, key: bytes) -> str:
    """A short keyed one-way hash: the same password gives the same 12 characters."""
    return hmac.new(key, value.encode("utf-8", "replace"), hashlib.sha256).hexdigest()[:12]


def is_secret(field: str, secret_fields: frozenset[str] = frozenset()) -> bool:
    """A field, parameter or header whose value is a credential."""
    return bool(SECRET_FIELD_RE.search(field)) or field in secret_fields


def mask_value(field: str, value: str, common_passwords: set[str], key: bytes = b"",
               secret_fields: frozenset[str] = frozenset()) -> str:
    """
    Keep ordinary field values (capped). For secret-looking fields, keep the
    value only if it is a known common password — the part worth studying — and
    otherwise reduce it to its length and a keyed fingerprint, so real secrets
    are never stored but a password tried again can still be counted.
    """
    if is_secret(field, secret_fields):
        if value in common_passwords:
            return value
        return f"[masked:{len(value)} chars #{password_fingerprint(value, key)}]"
    return value[:HEADER_VALUE_CAP]


def mask_form(form: dict[str, str], common_passwords: set[str], key: bytes = b"",
              secret_fields: frozenset[str] = frozenset()) -> dict[str, str]:
    return {name: mask_value(name, value, common_passwords, key, secret_fields) for name, value in form.items()}


def mask_query(query: str, common_passwords: set[str], key: bytes = b"",
               secret_fields: frozenset[str] = frozenset()) -> str:
    """
    A query string with its secret-looking parameters masked like form fields
    (?user=bob&password=...). One with no such parameter comes back exactly as
    sent, so probes read the way the client wrote them.
    """
    try:
        pairs = urllib.parse.parse_qsl(query, keep_blank_values=True)
    except ValueError:
        return query
    if not any(is_secret(name, secret_fields) for name, _ in pairs):
        return query
    return urllib.parse.urlencode([(name, mask_value(name, value, common_passwords, key, secret_fields))
                                   for name, value in pairs])


def mask_body(body_text: str, form: dict[str, str]) -> str:
    """
    The body as kept in the event. A parsed form is rebuilt from its masked
    fields, so a typed password can't survive here after being masked there;
    any other body that names a secret is reduced to its length.
    """
    if form:
        return urllib.parse.urlencode(form)[:BODY_EXCERPT_CAP]
    if SECRET_FIELD_RE.search(body_text):
        return f"[masked:{len(body_text)} chars]"
    return body_text[:BODY_EXCERPT_CAP]


def mask_url(url: str, common_passwords: set[str], key: bytes, secret_fields: frozenset[str] = frozenset()) -> str:
    """A URL with any secret parameters in its query masked (see mask_query)."""
    base, mark, query = url.partition("?")
    return base + mark + mask_query(query, common_passwords, key, secret_fields)


def mask_header(name: str, value: str, common_passwords: set[str], key: bytes,
                secret_fields: frozenset[str] = frozenset()) -> str:
    """
    A header value as kept in the event. Credentials never are: Authorization
    keeps its scheme, Cookie keeps its cookie names, Referer has its secret
    query parameters masked, and any other secret-looking header (X-Api-Key,
    X-Auth-Token) keeps only its length.
    """
    lower = name.lower()
    if lower == "referer":
        return mask_url(value, common_passwords, key, secret_fields)[:HEADER_VALUE_CAP]
    if lower in ("authorization", "proxy-authorization"):
        scheme, _, credentials = value.strip().partition(" ")
        return f"{scheme[:32]} [masked:{len(credentials)} chars]" if credentials else f"[masked:{len(value)} chars]"
    if lower == "cookie":
        names = [part.split("=", 1)[0].strip()[:HEADER_NAME_CAP] for part in value.split(";") if part.strip()]
        return "; ".join(f"{cookie}=[masked]" for cookie in names)[:HEADER_VALUE_CAP]
    if SECRET_FIELD_RE.search(name):
        return f"[masked:{len(value)} chars]"
    return value[:HEADER_VALUE_CAP]


def kept_headers(items: list[tuple[str, str]], common_passwords: set[str], key: bytes,
                 secret_fields: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    """
    The request's headers as kept in the event: at most MAX_HEADERS, names and
    values capped and credentials masked, and no more than HEADERS_TOTAL_CAP
    characters in all, so a client can't size the event.
    """
    kept, total = [], 0
    for name, value in items[:MAX_HEADERS]:
        name, value = name[:HEADER_NAME_CAP], mask_header(name, value, common_passwords, key, secret_fields)
        total += len(name) + len(value)
        if total > HEADERS_TOTAL_CAP:
            break
        kept.append((name, value))
    return kept


def clean_signal(value: object) -> object:
    """
    One browser-check signal, reduced to what the console shows: short text,
    a finite number, a yes/no, or a short list of short texts. Anything else
    (nested objects, NaN, broken Unicode) becomes None, so a crafted report
    can't produce an event the server refuses.
    """
    if isinstance(value, bool) or value is None:
        return value
    if isinstance(value, (int, float)):
        return value if math.isfinite(value) and abs(value) < 1e15 else None
    if isinstance(value, str):
        return value.encode("utf-8", "replace").decode()[:200]
    if isinstance(value, list):
        return [item.encode("utf-8", "replace").decode()[:100] for item in value[:20] if isinstance(item, str)]
    return None


# --------------------------------------------------------------------------
# Server (thin; all the decisions live in the pure functions above)
# --------------------------------------------------------------------------

class _State:
    """Shared config, the flood counters and the outbox of pending events."""

    def __init__(self) -> None:
        self.token = os.environ.get("TRIPWIRE_TOKEN", "")
        self.password_key = password_key(self.token)
        # None without a token: main() refuses to start, and tests give it their own.
        self.outbox = Outbox.from_env()
        # The installer's theme and name (THEME, SITE_NAME) are served until
        # site.json names others; a broken pair stops the decoy here, where
        # the installer's check sees it.
        self.installer_theme = Path(os.environ.get("DECOY_THEME_DIR") or DEFAULT_THEME_DIR)
        self.installer_name = kept(os.environ.get("DECOY_SITE_NAME"), SITE_NAME_RE)
        self.theme = load_theme(self.installer_theme)
        self.site = Site()
        self.site_file = Path(os.environ.get("DECOY_SITE_FILE")
                              or SENSOR_DIR.parent / "storage/app/decoy/site.json")
        self.bait_key = bait_key(self.token)
        self.static_fill_ins = site_fill_ins(serving_name(self.theme, self.installer_name), self.bait_key)
        self._site_stamp: tuple[int, int] | None = None
        self._site_checked = -math.inf
        self._site_lock = threading.Lock()
        self.refresh_site()
        self.trusted_proxy = os.environ.get("DECOY_TRUSTED_PROXY", "127.0.0.1")
        self.flake_rate = float(os.environ.get("DECOY_FLAKE_RATE", "0") or "0")
        self.common_passwords = _load_passwords(
            Path(os.environ.get("DECOY_PASSWORDS", SENSOR_DIR / "common_passwords.txt"))
        )
        # The disclosed browser-fingerprint test at /browser-check is served only
        # while this flag file exists; the admin toggles it (bawls:browser-check).
        self.browser_check_flag = Path(os.environ.get(
            "DECOY_BROWSER_CHECK_FLAG", SENSOR_DIR.parent / "storage/app/decoy/browser_check.enabled"))
        # Flood cap: at most this many stored events per source IP per minute, so
        # one scanner can't balloon the database. Overflow is counted, not stored,
        # and summarised as a single "(suppressed flood)" event per flush.
        self.cap = RateCap(env_int("DECOY_MAX_PER_MIN", 120))
        self.local_ip = "127.0.0.1"
        self.local_port = 0
        # Request threads only queue events; one sender thread does the
        # network I/O, so a slow or down ingest never holds up a response.
        self.wake = threading.Event()

    def browser_check_enabled(self) -> bool:
        try:
            return self.browser_check_flag.exists()
        except OSError:
            return False

    def refresh_site(self) -> None:
        """Follow site.json: at most one look every SITE_RECHECK_SECONDS, and a
        reload only when the file changed. A site that can't be served (a
        broken file, a theme that fails its checks) leaves the current one up."""
        if time.monotonic() - self._site_checked < SITE_RECHECK_SECONDS:
            return
        with self._site_lock:
            if time.monotonic() - self._site_checked < SITE_RECHECK_SECONDS:
                return
            self._site_checked = time.monotonic()
            try:
                stat = self.site_file.stat()
                stamp = (stat.st_mtime_ns, stat.st_size)
            except OSError:
                stamp = None
            if stamp == self._site_stamp:
                return
            self._site_stamp = stamp
            try:
                site = read_site(self.site_file) if stamp else Site()
                theme = load_theme(theme_dir_for(site, self.installer_theme, self.site_file.parent / "themes"))
                name = serving_name(theme, site.name or self.installer_name)
            except THEME_ERRORS as error:
                print(f"decoy site unchanged: {error}", file=sys.stderr)
                return
            self.static_fill_ins = site_fill_ins(name, self.bait_key)
            self.site, self.theme = site, theme

    def fill_ins(self, host_header: str, server_address: str) -> dict[str, str]:
        """Every fill-in for one request: the site's, plus the host it was asked by."""
        return {
            **self.static_fill_ins,
            "host": visitor_host(host_header, server_address, self.site.domain),
            "origin": "https://" + origin_host(host_header, server_address),
            "year": str(time.gmtime().tm_year),
        }

    def should_ship(self, ip: str) -> bool:
        """True while the source is under its per-minute cap (DECOY_MAX_PER_MIN)."""
        return self.cap.allow(ip)

    def drain_suppressed(self) -> list[dict]:
        """One summary event per source the cap turned requests away from, so a
        flood is still on record: how big it was, without a row per request."""
        return [
            make_event(
                "honeypot_http", source, self.local_ip, dst_port=self.local_port,
                raw={"method": "-", "path": "(suppressed flood)", "signature": "flood",
                     "decoy": "flood", "suppressed": suppressed, "status": 0},
            )
            for source, suppressed in self.cap.drain()
        ]

    def add(self, event: dict) -> None:
        if self.outbox.add(event):
            self.wake.set()

    def flush(self) -> None:
        self.outbox.flush(self.drain_suppressed())


def _load_passwords(path: Path) -> set[str]:
    """The common-password list: one a line, blank lines and # comments skipped."""
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return set()
    return {line.strip() for line in lines if line.strip() and not line.startswith("#")}


class DecoyHandler(BaseHTTPRequestHandler):
    server_version = FAKE_SERVER
    sys_version = ""
    protocol_version = "HTTP/1.1"
    # A client that stalls mid-request is dropped after this many seconds, so
    # slow connections can't pin the decoy's small thread budget (TasksMax).
    timeout = 10
    state: _State  # injected on the server

    def log_message(self, *args: object) -> None:
        """Silence stdout logging; events go to the ingest API instead."""

    def handle_one(self, send_body: bool) -> None:
        """Answer one request, whatever its verb (see PROBE_VERBS), and record it."""
        try:
            parsed = urllib.parse.urlsplit(self.path)
            path, query = parsed.path or "/", parsed.query
            if self.command == "CONNECT":
                # "CONNECT example.com:443": the target is the whole point.
                path, query = self.path, ""

            length = self.headers.get("Content-Length", "")
            length = int(length) if length.isdigit() else 0
            raw_body = self.rfile.read(min(length, BODY_READ_CAP)) if length else b""

            refused = self.headers.get(REFUSED_HEADER)
            if refused and path == REFUSED_PATH and self.client_address[0] == self.state.trusted_proxy:
                self._refused(refused, send_body)
                return

            self.state.refresh_site()

            # The disclosed, opt-in browser-fingerprint test — only when toggled
            # on. When off, /browser-check falls through to normal handling (an
            # unknown path), so it leaves no trace that the feature exists.
            if path.rstrip("/") == "/browser-check" and self.state.browser_check_enabled():
                self._browser_check(send_body, raw_body, path, query)
                return

            theme = self.state.theme
            status, filename, kind = resolve_route(path, theme, self.command)

            # A real static asset (css/js/image/font) that would otherwise 404 is
            # served as-is and not recorded — ordinary page-load noise.
            if kind == "error":
                asset = self._static_asset(path)
                if asset is not None:
                    body = self._read_file(theme.root, asset, 200)
                    self._respond(200, content_type_for(asset), body if send_body else b"",
                                  cache_control=asset_cache_control(query))
                    return

            if path in theme.flaky and random.random() < self.state.flake_rate:
                status, filename, kind = 503, theme.unavailable, "error"

            content_type = content_type_for(filename)
            payload = self._read_file(BAIT_DIR if kind == "bait" else theme.root, filename, status)
            if kind == "bait" or filename.lower().endswith(FILLED_PAGE_TYPES):
                payload = fill(payload, self._fill_ins(bait=kind == "bait"), filename)

            self._respond(status, content_type, payload if send_body else b"")
            self._record(path, query, raw_body, status, filename)
        except Exception as error:  # never let a prober crash the handler
            try:
                self._respond(500, "text/html; charset=utf-8", b"<h1>500</h1>")
            except Exception:
                pass
            print(f"handler error: {error}", file=sys.stderr)

    def _refused(self, request_line: str, send_body: bool) -> None:
        """A request the web server refused before proxying: answer its 400 and
        record the request as it was sent, not the error route it arrived by."""
        method, _, rest = request_line.strip().partition(" ")
        target = rest.rsplit(" ", 1)[0] if " " in rest else rest
        try:
            parsed = urllib.parse.urlsplit(target)
            path, query = parsed.path or "/", parsed.query
        except ValueError:
            path, query = target or "/", ""
        del self.headers[REFUSED_HEADER]   # the proxy's note, not something the client sent

        source = client_ip(self.client_address[0], self.headers.get("X-Forwarded-For"), self.state.trusted_proxy)
        if source == self.state.trusted_proxy:
            # From the server itself: the installer checking that refused
            # requests arrive. Answered with a marker and not recorded.
            self._respond(400, "text/plain; charset=utf-8", REFUSED_SELF_CHECK if send_body else b"")
            return

        self._respond(400, "text/html; charset=iso-8859-1", REFUSED_PAGE if send_body else b"")
        self.command = method[:16] or self.command   # the verb the client used; the error route is always a GET
        self._record(path, query, b"", 400, "refused")

    def do_GET(self) -> None:
        self.handle_one(send_body=True)

    def do_HEAD(self) -> None:
        self.handle_one(send_body=False)

    def do_POST(self) -> None:
        self.handle_one(send_body=True)

    def _browser_check(self, send_body: bool, raw_body: bytes, path: str, query: str) -> None:
        """Serve the disclosed fingerprint test (GET) or accept its result (POST)."""
        if self.command == "POST":
            fingerprint, summary = "", {}
            try:
                payload = json.loads(raw_body.decode("utf-8", "replace") or "{}")
                fingerprint = str(clean_signal(str(payload.get("fingerprint", ""))))[:64]
                signals = payload.get("signals") if isinstance(payload.get("signals"), dict) else {}
                keep = ("ua", "timezone", "screen", "cores", "memory", "fontCount",
                        "canvasRandomized", "webrtcIps", "fonts")
                summary = {k: clean_signal(signals.get(k)) for k in keep if k in signals}
                webgl = signals.get("webgl")
                if isinstance(webgl, dict):
                    summary["webgl_renderer"] = clean_signal(webgl.get("renderer"))
            except Exception:
                pass
            self._respond(204, "text/plain; charset=utf-8", b"")
            self._record(path, query, b"", 204, "browser-check", signature="browser_check",
                         extra={"browser_fingerprint": fingerprint, "browser_signals": summary})
            return

        payload = fill(self._read_file(BAIT_DIR, "browser-check.html", 200), self._fill_ins(bait=False),
                       "browser-check.html")
        self._respond(200, "text/html; charset=utf-8", payload if send_body else b"")
        self._record(path, query, b"", 200, "browser-check", signature="benign")

    def _fill_ins(self, bait: bool) -> dict[str, str]:
        """The fill-ins for this request: all of them for bait, the page ones otherwise."""
        values = self.state.fill_ins(self.headers.get("Host", ""), self.connection.getsockname()[0])
        return values if bait else {name: values[name] for name in PAGE_FILL_INS}

    def _static_asset(self, path: str) -> str | None:
        """Relative filename for an existing static asset in the theme, else None."""
        if Path(path).suffix.lower() not in ASSET_EXTS:
            return None
        rel = path.lstrip("/")
        root = self.state.theme.root
        try:
            candidate = (root / rel).resolve()
            candidate.relative_to(root)
            return rel if candidate.is_file() else None
        except (OSError, ValueError):
            return None

    @staticmethod
    def _read_file(root: Path, filename: str, status: int) -> bytes:
        candidate = (root / filename).resolve()
        try:
            # Stay inside root (the theme or the bait dir); never serve an arbitrary path.
            candidate.relative_to(root.resolve())
            return candidate.read_bytes()
        except (OSError, ValueError):
            return f"<!doctype html><title>{status}</title><h1>{status}</h1>".encode()

    def _respond(self, status: int, content_type: str, body: bytes, cache_control: str | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        if cache_control:
            self.send_header("Cache-Control", cache_control)
        self.send_header("Connection", "close")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _record(self, path: str, query: str, raw_body: bytes, status: int, decoy: str,
                signature: str | None = None, extra: dict | None = None) -> None:
        peer_port = self.client_address[1]
        src_ip = client_ip(self.client_address[0], self.headers.get("X-Forwarded-For"), self.state.trusted_proxy)

        # Flood cap: once a source is over its per-minute quota, count the hit
        # (for the suppressed-flood summary) and skip building the full event.
        if not self.state.should_ship(src_ip):
            return

        # What the client sent decides the label (classify, below); what is
        # kept has every credential masked: secret headers, form fields, the
        # body they came from and secret query parameters.
        common, key = self.state.common_passwords, self.state.password_key
        secret = self.state.theme.secret_fields
        headers = kept_headers(list(self.headers.items()), common, key, secret)
        header_map = dict(headers)
        header_names = [k for k, _ in headers]
        user_agent = self.headers.get("User-Agent", "")
        content_type = self.headers.get("Content-Type", "")
        accept = self.headers.get("Accept", "")
        accept_encoding = self.headers.get("Accept-Encoding", "")
        accept_language = self.headers.get("Accept-Language", "")

        # Passive shape signals: client hints and fetch-metadata a real browser
        # sends, and a stable fingerprint of the request's shape.
        client_hints = {k: v for k, v in header_map.items() if k.lower().startswith("sec-ch-")}
        sec_fetch = {k: v for k, v in header_map.items() if k.lower().startswith("sec-fetch-")}
        fingerprint = http_fingerprint(
            self.command, self.request_version, header_names, accept, accept_encoding, accept_language
        )

        form = mask_form(parse_form(raw_body, content_type), common, key, secret)
        body_text = raw_body.decode("utf-8", "replace")
        body_excerpt = mask_body(body_text, form)
        kept_query = mask_query(query, common, key, secret)

        local_ip, local_port = self.connection.getsockname()[:2]

        if signature is None:
            theme = self.state.theme
            signature = classify(self.command, path, query, body_text, user_agent, theme.pages, theme.logins)

        raw = {
            "method": self.command,
            "path": path[:HEADER_VALUE_CAP],
            "query": kept_query[:HEADER_VALUE_CAP],
            "http_version": self.request_version,
            "host": self.headers.get("Host", "")[:HEADER_VALUE_CAP],
            "user_agent": user_agent[:HEADER_VALUE_CAP],
            "referer": mask_url(self.headers.get("Referer", ""), common, key, secret)[:HEADER_VALUE_CAP],
            "accept": accept[:HEADER_VALUE_CAP],
            "accept_encoding": accept_encoding[:HEADER_VALUE_CAP],
            "accept_language": accept_language[:HEADER_VALUE_CAP],
            "client_hints": client_hints,
            "sec_fetch": sec_fetch,
            "http_fingerprint": fingerprint,
            "headers": header_map,
            "header_order": header_names,
            "form": form,
            "body_excerpt": body_excerpt,
            "signature": signature,
            "decoy": decoy,
            "status": status,
        }
        if is_login_attempt(self.command, path, self.state.theme.logins):
            raw["login_attempt"] = True
        # Sent by a browser on behalf of another site's page: never bans.
        if is_cross_site(self.headers.get("Host", ""), self.headers.get("Referer", ""), user_agent,
                         self.headers.get("Sec-Fetch-Site", "")):
            raw["cross_site"] = True
        if extra:
            raw.update(extra)

        self.state.add(make_event(
            "honeypot_http", src_ip, local_ip if is_ip(local_ip) else "127.0.0.1",
            src_port=peer_port, dst_port=local_port, raw=raw,
        ))


# Any other verb a prober might try is a probe too: answered like a GET and
# recorded. (http.server calls do_<VERB>; a verb with no method gets Python's
# own 501 page and would leave no record.) A fixed list, so the method stored
# with an event is always one of these names.
PROBE_VERBS = ("PUT", "DELETE", "OPTIONS", "PATCH", "PROPFIND", "PROPPATCH", "MKCOL", "MOVE", "COPY",
               "LOCK", "UNLOCK", "TRACE", "TRACK", "CONNECT", "SEARCH")
for _verb in PROBE_VERBS:
    setattr(DecoyHandler, f"do_{_verb}", DecoyHandler.do_POST)


def check_theme(root: str, name: str = "") -> int:
    """`--check-theme DIR [NAME]`: would the decoy serve this theme, under this
    site name? For the installer and the console's upload, so a theme passes
    one set of rules everywhere."""
    try:
        theme = load_theme(Path(root))
        if name and not SITE_NAME_RE.fullmatch(name):
            raise ValueError(f"{name!r} isn't a site name bawls can use")
        serving_name(theme, name)
    except THEME_ERRORS as error:
        print(f"{error}", file=sys.stderr)
        return 1
    print(f"theme {theme.name!r}: {len(theme.pages)} pages, {len(theme.logins)} sign-in forms")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args[:1] == ["--check-theme"] and len(args) in (2, 3):
        return check_theme(*args[1:])
    if args:
        print("usage: decoy_sensor.py [--check-theme DIR [SITE_NAME]]", file=sys.stderr)
        return 2

    try:
        state = _State()
    except THEME_ERRORS as error:
        print(f"cannot load the decoy theme: {error}", file=sys.stderr)
        return 2
    if state.outbox is None:
        return 2

    listen = os.environ.get("DECOY_LISTEN", "127.0.0.1:8088")
    host, _, port = listen.rpartition(":")
    server = ThreadingHTTPServer((host or "127.0.0.1", int(port)), DecoyHandler)
    DecoyHandler.state = state
    state.local_ip = host if (is_ip(host) and host != "0.0.0.0") else "127.0.0.1"
    state.local_port = int(port)

    stop = threading.Event()

    def sender() -> None:
        while not stop.is_set():
            state.wake.wait(FLUSH_SECONDS)   # a full batch, or every FLUSH_SECONDS
            state.wake.clear()
            state.flush()

    threading.Thread(target=sender, daemon=True).start()

    # shutdown() must run off the serve_forever thread, so hand it to a helper
    # thread rather than calling it from the signal handler directly.
    def terminate(*_: object) -> None:
        stop.set()
        state.wake.set()
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, terminate)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        state.flush()
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
