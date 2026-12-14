#!/usr/bin/env python3
"""
Turn a site the owner uploaded in the console into a theme the decoy serves.

    site_upload.py ZIP DEST [LABEL]

The console (app/Services/DecoySite.php) runs this as the app's own user and
moves DEST into place when it succeeds. DEST must not exist yet.

What it takes:
- plain files only: no links, no names that climb out (.., /abs), no
  password-protected entries;
- at most MAX_FILES files and MAX_BYTES unpacked, so a small zip can't fill
  the disk;
- what the decoy serves (pages, styles, scripts, images, fonts). Anything
  else, and names a web address can't carry as they are, are left out and
  listed. Hidden files and the junk zip tools add (__MACOSX) are dropped;
- one folder wrapped around everything (how most zips come) is taken off;
- index.html at the top.

A site that brings no theme.json gets one: each page answers at its file
name and its clean address (about.html at /about.html and /about), and a form
with a password field becomes a sign-in whose posts the decoy records. Missing
404/503 pages are the plain server ones. Either way the result goes through
the decoy's own checks (load_theme).

On success prints a JSON summary; on failure prints one line for the console
to show as it is, removes DEST and exits 1.
"""

from __future__ import annotations

import json
import re
import shutil
import stat
import sys
import urllib.parse
import zipfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))   # run with python3 -I

from decoy_sensor import ASSET_EXTS, BAIT_PAGES, CONTENT_TYPES, SENSOR_DIR, THEME_ERRORS, load_theme  # noqa: E402

MAX_FILES = 2000
MAX_BYTES = 100 * 1024 * 1024
PAGE_TYPES = (".html", ".htm")
# What the decoy serves: pages, the other text types it serves as pages when
# a theme lists them, and its static assets.
KEPT_TYPES = frozenset({*PAGE_TYPES, *CONTENT_TYPES})
LISTED_TYPES = (*PAGE_TYPES, *(set(CONTENT_TYPES) - ASSET_EXTS))   # served only when theme.json lists them
SAFE_SEGMENT = re.compile(r"[A-Za-z0-9_~-][A-Za-z0-9._~-]{0,99}")
JUNK = re.compile(r"(^|/)(__MACOSX|Thumbs\.db|desktop\.ini)(/|$)", re.IGNORECASE)
PLAIN_ERRORS = SENSOR_DIR / "themes" / "web-server"   # Apache's own 404/503, like the decoy's banner
SHOWN = 8   # names listed in a warning before "and N more"


class UploadError(Exception):
    """Why an upload can't be used, in words the console shows as they are."""


def listed(names: list[str]) -> str:
    more = len(names) - SHOWN
    return ", ".join(names[:SHOWN]) + (f" and {more} more" if more > 0 else "")


def member_files(archive: zipfile.ZipFile) -> list[tuple[zipfile.ZipInfo, str]]:
    """The archive's files with their names checked, junk and hidden ones
    dropped, and one wrapping folder taken off."""
    files, seen = [], set()
    for info in archive.infolist():
        name = info.filename
        if stat.S_ISLNK(info.external_attr >> 16):
            raise UploadError(f"{name} is a link; the zip may only hold plain files.")
        if info.flag_bits & 0x1:
            raise UploadError("The zip is password-protected; upload one without a password.")
        if name.startswith("/") or "\\" in name or ":" in name or "\0" in name \
                or ".." in PurePosixPath(name).parts:
            raise UploadError(f"{name} points outside the site; the zip may only hold the site's own files.")
        if info.is_dir() or JUNK.search(name):
            continue
        if any(part.startswith(".") for part in PurePosixPath(name).parts):
            continue
        if name in seen:
            raise UploadError(f"{name} is in the zip twice.")
        seen.add(name)
        files.append((info, name))

    tops = {PurePosixPath(name).parts[0] for _, name in files}
    if len(tops) == 1 and all("/" in name for _, name in files):
        wrapper = tops.pop() + "/"
        files = [(info, name.removeprefix(wrapper)) for info, name in files]
    return files


def unpack(zip_path: Path, dest: Path) -> tuple[list[str], list[str]]:
    """Write the site's files into dest. Returns (kept, left out)."""
    try:
        archive = zipfile.ZipFile(zip_path)
    except (zipfile.BadZipFile, OSError):
        raise UploadError("That file isn't a zip archive, or it's damaged.") from None

    with archive:
        files = member_files(archive)
        kept, left_out = [], []
        for info, name in files:
            if Path(name).suffix.lower() in KEPT_TYPES and all(SAFE_SEGMENT.fullmatch(p) for p in name.split("/")):
                kept.append((info, name))
            else:
                left_out.append(name)
        if len(kept) > MAX_FILES:
            raise UploadError(f"The site has more than {MAX_FILES:,} files; bawls takes up to {MAX_FILES:,}.")
        too_big = f"Unpacked, the site is over {MAX_BYTES // 1024 // 1024} MB; bawls takes up to that."
        if sum(info.file_size for info, _ in kept) > MAX_BYTES:
            raise UploadError(too_big)
        if "index.html" not in {name for _, name in kept}:
            raise UploadError("There's no index.html at the top of the zip (or of its one folder); "
                              "the decoy needs a home page.")

        dest.mkdir(mode=0o755)
        written = 0
        try:
            for info, name in kept:
                target = dest / name
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(info) as source, open(target, "xb") as out:
                    while chunk := source.read(1 << 16):
                        written += len(chunk)
                        if written > MAX_BYTES:
                            raise UploadError(too_big)
                        out.write(chunk)
        except (zipfile.BadZipFile, EOFError, OSError, NotImplementedError) as error:
            raise UploadError(f"The zip couldn't be unpacked ({error}).") from None
    return [name for _, name in kept], sorted(left_out)


class PageScan(HTMLParser):
    """The forms a page has, and the other websites it loads files from."""

    LOADS = {"script": "src", "img": "src", "iframe": "src", "source": "src", "video": "src",
             "audio": "src", "embed": "src", "track": "src", "link": "href"}
    LINK_LOADS = {"stylesheet", "icon", "preload", "modulepreload", "manifest", "prefetch",
                  "preconnect", "dns-prefetch", "apple-touch-icon"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.forms: list[dict] = []
        self.hosts: set[str] = set()
        self.password_fields: set[str] = set()
        self._form: dict | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        if tag == "form":
            self._form = {"action": values.get("action", "").strip(),
                          "method": values.get("method", "get").strip().lower(), "password": False}
            self.forms.append(self._form)
        elif tag == "input" and values.get("type", "").lower() == "password":
            if values.get("name"):
                self.password_fields.add(values["name"])
            if self._form is not None:
                self._form["password"] = True
        if tag == "link" and not set(values.get("rel", "").lower().split()) & self.LINK_LOADS:
            return
        host = other_website(values.get(self.LOADS.get(tag, ""), ""))
        if host:
            self.hosts.add(host)

    def handle_endtag(self, tag: str) -> None:
        if tag == "form":
            self._form = None


def other_website(url: str) -> str:
    """The host a URL fetches from, if that is another website."""
    url = url.strip()
    if url.startswith("//") or re.match(r"https?://", url, re.IGNORECASE):
        return (urllib.parse.urlsplit(url if not url.startswith("//") else "https:" + url).hostname or "").lower()
    return ""


CSS_URL = re.compile(r"""(?:url\(\s*|@import\s+)['"]?((?:https?:)?//[^'")\s;]+)""", re.IGNORECASE)


def page_urls(name: str) -> list[str]:
    """Where a file answers: index.html at its folder, about.html at /about and
    /about.html, anything else at its own name."""
    path = PurePosixPath(name)
    urls = ["/" + name]
    if path.suffix.lower() in PAGE_TYPES:
        folder = "" if str(path.parent) == "." else "/" + str(path.parent)
        if path.stem.lower() == "index":
            urls = [folder + "/", folder] if folder else ["/"]
            urls.append("/" + name)
        else:
            urls.append("/" + str(path.with_suffix("")))
    return urls


def page_map(kept: list[str]) -> dict[str, str]:
    """URL -> file for every page; a bait path stays the bait's."""
    pages: dict[str, str] = {}
    for name in sorted(kept):
        if name.lower().endswith(LISTED_TYPES):
            for url in page_urls(name):
                if url not in BAIT_PAGES:
                    pages.setdefault(url, name)
    return pages


def describe(dest: Path, kept: list[str], label: str) -> tuple[dict, list[str]]:
    """A theme.json for a site that brought none, and what's worth telling the
    owner about its pages."""
    logins: dict[str, str] = {}
    hosts: set[str] = set()
    password_fields: set[str] = set()
    elsewhere: set[str] = set()
    other_forms: list[str] = []
    for name in sorted(kept):
        if name.lower().endswith(".css"):
            css = (dest / name).read_text(encoding="utf-8", errors="replace")
            hosts |= {other_website(url) for url in CSS_URL.findall(css)} - {""}
        if not name.lower().endswith(PAGE_TYPES):
            continue
        scan = PageScan()
        scan.feed((dest / name).read_text(encoding="utf-8", errors="replace"))
        hosts |= scan.hosts
        password_fields |= scan.password_fields
        here = page_urls(name)[0]
        for form in scan.forms:
            target = urllib.parse.urlsplit(urllib.parse.urljoin("https://site.invalid" + here, form["action"]))
            if target.hostname != "site.invalid":
                elsewhere.add(target.hostname or form["action"])
            elif form["password"] and form["method"] == "post":
                if (target.path or "/") not in BAIT_PAGES:
                    logins.setdefault(target.path or "/", name)
            elif name not in other_forms:
                other_forms.append(name)

    for filename in ("404.html", "503.html"):
        if filename not in kept:
            shutil.copyfile(PLAIN_ERRORS / filename, dest / filename)
    theme = {"name": label, "pages": page_map(kept), "flaky": [], "logins": logins,
             # Whatever they're called, what's typed in them is masked like a password.
             "secret_fields": sorted(password_fields),
             "not_found": "404.html", "unavailable": "503.html"}

    warnings = []
    if hosts:
        warnings.append(f"Loads files from other websites ({listed(sorted(hosts))}): visitors' browsers "
                        "fetch them from there, and those sites see who looks at your decoy.")
    if elsewhere:
        warnings.append(f"Has forms that send to another website ({listed(sorted(elsewhere))}), "
                        "so the decoy never sees what's typed in them.")
    if other_forms:
        warnings.append(f"Has forms that aren't sign-ins ({listed(other_forms)}): what someone types "
                        "in them is recorded with the request.")
    return theme, warnings


def make_theme(zip_path: Path, dest: Path, label: str) -> dict:
    """Unpack, describe and check one upload into dest, which mustn't exist
    yet. Raises UploadError."""
    kept, left_out = unpack(zip_path, dest)
    warnings = []
    if left_out:
        warnings.append(f"Left out {len(left_out)} file{'s' if len(left_out) != 1 else ''} the decoy "
                        "doesn't serve as they are (only pages, styles, scripts, images and fonts, with "
                        f"names of letters, digits and . _ - ~): {listed(left_out)}.")

    included = "theme.json" in kept
    if not included:
        theme, found = describe(dest, kept, label)
        warnings += found
        (dest / "theme.json").write_text(json.dumps(theme, indent=4) + "\n", encoding="utf-8")
    try:
        loaded = load_theme(dest)
    except THEME_ERRORS as error:
        raise UploadError(f"Its theme.json can't be used: {error}") from None

    for path in [dest, *dest.rglob("*")]:
        path.chmod(0o755 if path.is_dir() else 0o644)
    return {
        "name": loaded.name,
        "pages": len(set(loaded.pages.values())),
        "sign_ins": len(loaded.logins),
        "files": len(kept),
        "theme_json": "included" if included else "made",
        "named": loaded.named and not loaded.fixed_name,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) not in (2, 3):
        print("usage: site_upload.py ZIP DEST [LABEL]", file=sys.stderr)
        return 2
    zip_path, dest = Path(args[0]), Path(args[1])
    label = args[2] if len(args) == 3 else dest.name
    if dest.exists() or dest.is_symlink():
        print(f"{dest} already exists.", file=sys.stderr)
        return 1
    try:
        summary = make_theme(zip_path, dest, label)
    except UploadError as error:
        shutil.rmtree(dest, ignore_errors=True)
        print(error, file=sys.stderr)
        return 1
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
