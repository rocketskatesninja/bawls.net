"""A network gateway's remote-access sign-in: the one page a VPN or router
admin interface shows on the internet, with nothing else to browse. Generic on
purpose, with no vendor's colours, logo, model number or paths: slate and
white, the system's own fonts, and the usual authorized-use notice. Needs no
name; it shows the address it was reached at ({{host}})."""

import kit

HOST = "{{host}}"

CSS = """\
:root {
  --page: #e8ecf0; --panel: #fff; --ink: #1f2933; --muted: #5b6875; --rule: #d3dae1;
  --slate: #2c3a47; --accent: #1d6f8a; --accent-deep: #155a71; --bad: #a12d2d;
  --font: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; min-height: 100vh; display: flex; flex-direction: column; background: var(--page); color: var(--ink); font: 400 1rem/1.5 var(--font); }
.bar { display: flex; align-items: center; gap: 12px; padding: 12px 24px; background: var(--slate); color: #fff; }
.bar svg { flex: none; }
.bar strong { font-weight: 600; }
.bar span { color: #b9c5d0; overflow-wrap: anywhere; }
main { flex: 1; display: grid; place-items: center; padding: 40px 16px; }
.card { width: min(100%, 380px); background: var(--panel); border: 1px solid var(--rule); border-radius: 6px; box-shadow: 0 1px 2px rgba(31, 41, 51, .08); }
.card-head { padding: 20px 26px 0; }
h1 { margin: 0; font-size: 1.35rem; font-weight: 600; }
.card-head p { margin: 4px 0 0; color: var(--muted); font-size: .95rem; overflow-wrap: anywhere; }
form { padding: 6px 26px 24px; }
label { display: block; margin: 14px 0 5px; font-size: .9rem; font-weight: 600; }
input { width: 100%; height: 40px; padding: 0 10px; border: 1px solid #aeb8c2; border-radius: 4px; background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--accent); outline: 3px solid #cde3ea; }
button { width: 100%; height: 40px; margin-top: 20px; border: 0; border-radius: 4px; background: var(--accent); color: #fff; font: 600 1rem var(--font); cursor: pointer; }
button:hover { background: var(--accent-deep); }
button:focus-visible { outline: 3px solid #cde3ea; outline-offset: 2px; }
.error { display: flex; gap: 8px; margin: 14px 0 0; padding: 10px 12px; border: 1px solid #e3b4b4; border-radius: 4px; background: #fbeeee; color: var(--bad); font-size: .9rem; }
.error svg { flex: none; margin-top: 1px; }
.notice { margin: 0; padding: 14px 26px; border-top: 1px solid var(--rule); background: #f6f8fa; color: var(--muted); font-size: .85rem; border-radius: 0 0 6px 6px; }
footer { padding: 14px 24px 18px; color: var(--muted); font-size: .85rem; text-align: center; }
.oops { width: min(100%, 520px); padding: 28px; background: var(--panel); border: 1px solid var(--rule); border-radius: 6px; }
.oops p { margin: 8px 0 0; color: var(--muted); }
"""

ICON = ('<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true">'
        '<rect x="2" y="7" width="22" height="12" rx="2" fill="none" stroke="#fff" stroke-width="1.8"/>'
        '<circle cx="7" cy="13" r="1.4" fill="#6fd39a"/><circle cx="11.5" cy="13" r="1.4" fill="#6fd39a"/>'
        '<path d="M15.5 13h5" stroke="#fff" stroke-width="1.8"/></svg>')

WARN = ('<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true">'
        '<circle cx="9" cy="9" r="8" fill="#a12d2d"/><path d="M9 4.5v5.5M9 12.6v.9" stroke="#fff" stroke-width="2"/></svg>')

NOTICE = ("This system is for authorized users only. Activity is logged and monitored, and evidence of misuse "
          "may be reported to the authorities.")


def head(title: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
"""


BAR = f'<header class="bar">{ICON}<strong>Network gateway</strong><span>{HOST}</span></header>'


def signin(failed: bool) -> str:
    error = (f'<p class="error" role="alert">{WARN}<span>Incorrect username or password. After 5 failed attempts, '
             f'sign-in from your address is blocked for 10 minutes.</span></p>') if failed else ""
    return (head(f"Sign in | {HOST}") + f"""<body>
{BAR}
<main>
  <div class="card">
    <div class="card-head"><h1>Sign in</h1><p>Remote access to {HOST}</p></div>
    <form method="post" action="/auth" data-demo>
      {error}
      <label for="username">Username</label>
      <input id="username" name="username" type="text" autocomplete="username" autocapitalize="none" spellcheck="false" required>
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <button type="submit">Sign in</button>
    </form>
    <p class="notice">{NOTICE}</p>
  </div>
</main>
<footer>Need access? Contact your network administrator.</footer>
</body>
</html>
""")


def plain(title: str, heading: str, text: str) -> str:
    return (head(title) + f"""<body>
{BAR}
<main><div class="oops"><h1>{heading}</h1><p>{text}</p></div></main>
</body>
</html>
""")


NOT_FOUND = plain("404 Not Found", "Not found", 'The requested page doesn\'t exist on this device. <a href="/">Go to sign-in</a>.')
UNAVAILABLE = plain("503 Service Unavailable", "Service temporarily unavailable",
                    "The management service is restarting. Try again in a minute.")

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">'
           '<rect width="32" height="32" rx="6" fill="#2c3a47"/>'
           '<rect x="5" y="10" width="22" height="12" rx="2" fill="none" stroke="#fff" stroke-width="2"/>'
           '<circle cx="10" cy="16" r="1.6" fill="#6fd39a"/><circle cx="14.5" cy="16" r="1.6" fill="#6fd39a"/></svg>')


def build():
    site = kit.Site(
        slug="network-gateway",
        name="Network gateway",
        description="A network gateway's remote-access sign-in page, generic with no vendor's look. Needs no name.",
        named=False,
    )
    site.page(["/", "/index.html"], "index.html", signin(failed=False))
    site.login("/auth", "auth-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.page(["/favicon.svg", "/favicon.ico"], "favicon.svg", FAVICON)
    site.page("/robots.txt", "robots.txt", "User-agent: *\nDisallow: /\n")
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    return site
