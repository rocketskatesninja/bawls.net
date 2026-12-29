#!/usr/bin/env python3
"""
Theme kit: builds the decoy's built-in themes from short Python files, and
tidies hand-made ones. Standard library only.

    python3 bin/theme-kit/kit.py build [NAME ...]   themes/NAME.py -> sensors/themes/NAME/ (all if none named)
    python3 bin/theme-kit/kit.py finish DIR         typeset + stamp a hand-made theme in place

A theme file (themes/<name>.py, underscores for hyphens) imports kit, defines

    def build() -> kit.Site

and fills a Site with pages, sign-in forms and assets. What every site's pages
share (the <head>, the nav links, the page shell) is here too: head(),
nav_links(), document(), inner() and unavailable(). The kit then:

  * keeps the last words of each longer paragraph together (typeset), so no
    paragraph ends on a lone word on a phone;
  * stamps every /assets/ link with the file's content hash (?v=...), which
    the decoy serves as cacheable for a year;
  * writes theme.json, the file the decoy reads.

Pages may say {{site_name}}, {{host}}, {{origin}} and {{year}}; the decoy
fills them in as it serves them. A theme that says {{site_name}} is "named":
it isn't served until the site has a name.

The sensor tests rebuild every kit theme and compare it with what's in
sensors/themes/, so edit the theme file here and rebuild, never the output.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

sys.modules.setdefault("kit", sys.modules[__name__])   # theme files import kit, also when it runs as a script

KIT_DIR = Path(__file__).resolve().parent
REPO = KIT_DIR.parent.parent
THEMES_OUT = REPO / "sensors" / "themes"
FONTS = KIT_DIR / "fonts"
GENERATOR = "bin/theme-kit"   # theme.json says who built it; only those are rebuilt

# Every sign-in form in a theme is a demo: it shows its message and sends
# nothing, so what a real visitor types never leaves their browser. Only a
# client that posts the form itself (a bot) reaches the server.
DEMO_FORMS_JS = """\
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form[data-demo]').forEach((form) => {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      form.reset();
      const message = form.querySelector('.form-msg');
      if (message) message.hidden = false;
    });
  });
});
"""


def head(title: str, description: str) -> str:
    """A page's <html> and <head>, with the theme's stylesheet, script and favicon."""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
"""


def nav_links(nav: list[tuple[str, str]], current: str) -> str:
    """The main menu's links from (label, url) pairs, the current page marked."""
    here = ' aria-current="page"'
    return "".join(f'<a href="{url}"{here if url == current else ""}>{label}</a>' for label, url in nav)


def document(title: str, description: str, top: str, main: str, foot: str) -> str:
    """A whole page: the site's header (top), its content and its footer."""
    return (head(title, description) + "<body>\n" + top
            + f'<main id="main">\n{main}\n</main>\n' + foot + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    """An inner page's content: a heading band, then the body."""
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


def unavailable(title: str, heading: str, text: str) -> str:
    """The 503 page: no header or footer, as when the site itself is down."""
    return (head(title, "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>{heading}</h1>
<p>{text}</p>
</div></main>
</body>
</html>
""")


@dataclass
class Site:
    """One theme: its pages (URL -> file), sign-in results, and files."""
    slug: str
    name: str
    description: str
    named: bool
    files: dict[str, bytes] = field(default_factory=dict)
    pages: dict[str, str] = field(default_factory=dict)
    logins: dict[str, str] = field(default_factory=dict)
    flaky: list[str] = field(default_factory=list)
    not_found: str = "404.html"
    unavailable: str = "503.html"

    def file(self, filename: str, content: str | bytes) -> None:
        """A file in the theme, served only if a page or asset link names it."""
        self.files[filename] = content.encode() if isinstance(content, str) else content

    def page(self, urls: str | list[str], filename: str, content: str | bytes) -> None:
        """A page served at each of urls."""
        self.file(filename, content)
        for url in [urls] if isinstance(urls, str) else urls:
            self.pages[url] = filename

    def login(self, url: str, failed_filename: str, content: str) -> None:
        """What a sign-in form posted to url answers: its failed-sign-in page."""
        self.file(failed_filename, content)
        self.logins[url] = failed_filename

    def pages_from(self, pages: list[tuple], render) -> None:
        """The site's own pages, from (url, filename, title, main, description)
        rows: render(title, description, url, main) makes each one."""
        for url, filename, title, main, description in pages:
            self.page(url, filename, render(title, description, url, main))

    def signin(self, url: str, render) -> None:
        """A demo sign-in at url (/portal -> portal.html, portal-failed.html for
        what a post gets back) and the script that keeps it in the browser.
        render(failed) makes the page."""
        stem = url.strip("/")
        self.page(url, f"{stem}.html", render(failed=False))
        self.login(url, f"{stem}-failed.html", render(failed=True))
        self.file("assets/site.js", DEMO_FORMS_JS)

    def font(self, *names: str) -> None:
        """Copy kit fonts (fonts/<family>-<weight>.woff2) into assets/fonts/,
        each family with its licence (fonts/<family>-OFL.txt)."""
        for name in names:
            family = name.rsplit("-", 1)[0]
            self.file(f"assets/fonts/{name}.woff2", (FONTS / f"{name}.woff2").read_bytes())
            self.file(f"assets/fonts/{family}-OFL.txt", (FONTS / f"{family}-OFL.txt").read_bytes())

    def basics(self, urls: list[str], favicon_svg: str, private: list[str]) -> None:
        """What every site has: a sitemap of urls, a robots.txt that keeps
        crawlers off the private paths (sign-ins), and a favicon (an SVG, also
        answered at /favicon.ico as many sites do)."""
        listed = "".join(f"<url><loc>{{{{origin}}}}{url}</loc></url>\n" for url in urls)
        self.page("/sitemap.xml", "sitemap.xml",
                  '<?xml version="1.0" encoding="UTF-8"?>\n'
                  f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{listed}</urlset>\n')
        disallow = "".join(f"Disallow: {path}\n" for path in private)
        self.page("/robots.txt", "robots.txt", f"User-agent: *\nAllow: /\n{disallow}Sitemap: {{{{origin}}}}/sitemap.xml\n")
        self.page(["/favicon.svg", "/favicon.ico"], "favicon.svg", favicon_svg)

    def theme_json(self) -> bytes:
        data = {"name": self.name, "description": self.description, "generator": GENERATOR,
                "named": self.named, "pages": self.pages, "flaky": self.flaky, "logins": self.logins,
                "not_found": self.not_found, "unavailable": self.unavailable}
        return (json.dumps(data, indent=4) + "\n").encode()


# --------------------------------------------------------------------------
# Typeset: keep the end of every longer paragraph together
# --------------------------------------------------------------------------
#
# CSS text-wrap: balance handles short blocks, but browsers stop balancing
# long ones (Chrome past 6 lines, Firefox past 10), which happens on phones.
# The last three words are joined with non-breaking spaces when together
# they're short (MAX_TAIL characters, so the phrase can't overflow a
# phone-width column), otherwise the last two. Idempotent.

MIN_WORDS = 12
MAX_TAIL = 24
BLOCK = re.compile(r"(<(p|li|blockquote)\b[^>]*>)(.*?)(</\2>)", re.S)
NBSP = " "


def _join_tail(inner: str) -> str:
    parts = re.split(r"(<[^>]+>)", inner)                       # text at even indexes, tags at odd
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("&nbsp;", NBSP)
    words = re.findall(r"[^\s ]+", "".join(parts[::2]))
    if len(words) < MIN_WORDS:
        return inner
    separators_left = (3 if len(" ".join(words[-3:])) <= MAX_TAIL else 2) - 1
    seen_word = False
    for i in range(len(parts) - 1 if len(parts) % 2 else len(parts) - 2, -1, -2):
        chars = list(parts[i])
        j = len(chars) - 1
        while j >= 0 and separators_left:
            if chars[j] in " \t\r\n" + NBSP:
                start = j
                while start > 0 and chars[start - 1] in " \t\r\n" + NBSP:
                    start -= 1
                if seen_word:
                    chars[start:j + 1] = [NBSP]
                    separators_left -= 1
                j = start - 1
            else:
                seen_word = True
                j -= 1
        parts[i] = "".join(chars)
        if not separators_left:
            break
    return "".join(p.replace(NBSP, "&nbsp;") if k % 2 == 0 else p for k, p in enumerate(parts))


def typeset(html: str) -> str:
    return BLOCK.sub(lambda m: m.group(1) + _join_tail(m.group(3)) + m.group(4), html)


# --------------------------------------------------------------------------
# Stamp: version every asset link with its file's hash
# --------------------------------------------------------------------------

ASSET_LINK = re.compile(r'((?:href|src)="/assets/)([^"?#]+)(?:\?v=[^"]*)?"')


def asset_hash(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()[:10]


def stamp(html: str, read_asset) -> str:
    """read_asset(relative path under assets/) -> bytes."""
    return ASSET_LINK.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={asset_hash(read_asset(m.group(2)))}"', html)


# --------------------------------------------------------------------------
# Building
# --------------------------------------------------------------------------

def theme_modules() -> dict[str, Path]:
    """Every kit theme: output name -> its theme file."""
    return {path.stem.replace("_", "-"): path for path in sorted((KIT_DIR / "themes").glob("*.py"))}


def built(name: str) -> dict[str, bytes]:
    """A kit theme as it should be on disk: filename -> bytes, theme.json included."""
    path = theme_modules()[name]
    spec = importlib.util.spec_from_file_location(f"theme_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    site = module.build()
    if site.slug != name:
        raise SystemExit(f"{path.name} builds {site.slug!r}, expected {name!r}")
    files = dict(site.files)
    for filename, content in files.items():
        if filename.endswith(".html"):
            html = typeset(content.decode())
            html = stamp(html, lambda rel: files[f"assets/{rel}"])
            files[filename] = html.encode()
    files["theme.json"] = site.theme_json()
    return files


def on_disk(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def write(name: str) -> None:
    """Build a kit theme into sensors/themes/<name>/, replacing a previous build only."""
    target = THEMES_OUT / name
    previous = target / "theme.json"
    if target.exists() and (not previous.is_file() or json.loads(previous.read_text()).get("generator") != GENERATOR):
        raise SystemExit(f"{target} wasn't built by the theme kit; not replacing it")
    files = built(name)
    staging = Path(tempfile.mkdtemp(prefix=f".{name}-", dir=THEMES_OUT))
    try:
        for filename, content in files.items():
            out = staging / filename
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(content)
        staging.chmod(0o755)
        if target.exists():
            shutil.rmtree(target)
        staging.rename(target)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    print(f"built {name}: {len(files)} files")


def finish(root: Path) -> None:
    """Typeset and stamp a hand-made theme in place."""
    changed = 0
    for page in sorted(root.glob("*.html")):
        html = page.read_text(encoding="utf-8")
        new = stamp(typeset(html), lambda rel: (root / "assets" / rel).read_bytes())
        if new != html:
            page.write_text(new, encoding="utf-8")
            changed += 1
    print(f"finished {root.name}: {changed} page(s) changed")


def main(args: list[str]) -> int:
    if args[:1] == ["build"]:
        names = args[1:] or list(theme_modules())
        unknown = [name for name in names if name not in theme_modules()]
        if unknown:
            print(f"no theme file for: {', '.join(unknown)} (have: {', '.join(theme_modules())})", file=sys.stderr)
            return 2
        for name in names:
            write(name)
        return 0
    if args[:1] == ["finish"] and len(args) == 2:
        finish(Path(args[1]).resolve())
        return 0
    print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
