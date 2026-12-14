"""A small web host: shared and managed hosting, email and domains for small
businesses and agencies, with a control panel sign-in for the decoy to record.
Takes the site's name ({{site_name}}).

Look: a petrol-dark header and hero, white pages, server-LED amber, and the
status page's uptime bars as the one memorable thing (in the hero and on
/status). IBM Plex Sans, an OFL typeface, self-hosted. No forms but sign-in,
no people, no logos, phone numbers in the fictional 555-01xx range."""

NAME = "{{site_name}}"
YEAR = "{{year}}"

NAV = [("Plans", "/plans"), ("Status", "/status"), ("Help", "/help"), ("About", "/about")]

MARK = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true">'
        '<rect x="3" y="4" width="24" height="9" rx="2" fill="#f2a93b"/>'
        '<rect x="3" y="17" width="24" height="9" rx="2" fill="#f2a93b"/>'
        '<circle cx="8" cy="8.5" r="1.6" fill="#102a2e"/><circle cx="8" cy="21.5" r="1.6" fill="#102a2e"/>'
        '<path d="M13 8.5h9M13 21.5h9" stroke="#102a2e" stroke-width="1.6"/></svg>')

CSS = """\
@font-face { font-family: "IBM Plex Sans"; src: url(/assets/fonts/ibm-plex-sans-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "IBM Plex Sans"; src: url(/assets/fonts/ibm-plex-sans-600.woff2) format("woff2"); font-weight: 600; font-display: swap; }

:root {
  --paper: #fbfbfa; --panel: #fff; --ink: #14201f; --muted: #52605e; --rule: #dde3e1;
  --petrol: #102a2e; --petrol-2: #183a3f; --on-dark: #c7d6d4; --amber: #f2a93b; --amber-deep: #c9821a;
  --up: #2f9e66; --slow: #e0a32e; --down: #c4423a; --link: #146c78;
  --font: "IBM Plex Sans", system-ui, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.0625rem/1.6 var(--font); font-variant-numeric: tabular-nums; }
h1, h2, h3 { font-weight: 600; line-height: 1.12; margin: 0 0 .5em; text-wrap: balance; }
h1 { font-size: clamp(2.2rem, 4.2vw, 3.3rem); letter-spacing: -.01em; }
h2 { font-size: clamp(1.6rem, 2.6vw, 2.1rem); }
h3 { font-size: 1.15rem; margin-bottom: .35em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--link); text-underline-offset: .18em; }
a:hover { color: var(--petrol); }
:focus-visible { outline: 3px solid var(--amber); outline-offset: 2px; }
.wrap { max-width: 1160px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--panel); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Header (dark, joined to the hero on the home page) */
.top { background: var(--petrol); color: #fff; }
.top-in { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 32px; min-height: 68px; }
.brand { display: flex; align-items: center; gap: 10px; min-width: 0; color: inherit; text-decoration: none; font-weight: 600; font-size: 1.2rem; }
.brand svg { flex: none; }
.top .brand { max-width: 320px; }
.brand span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.links { display: flex; gap: 26px; margin-right: auto; }
.links a { color: var(--on-dark); text-decoration: none; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: #fff; text-decoration: underline; text-decoration-color: var(--amber); text-decoration-thickness: 2px; }
.top-actions { display: flex; gap: 10px; }
@media (max-width: 900px) {
  .top-in { padding-top: 12px; padding-bottom: 12px; }
  .brand { flex: 1 1 auto; }
  .links { order: 3; width: 100%; flex-wrap: wrap; gap: 6px 20px; }
}
@media (max-width: 560px) { .top-actions .sales { display: none; } }

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 20px;
  border: 1px solid var(--amber); border-radius: 6px; background: var(--amber); color: var(--petrol);
  font: 600 1rem/1 var(--font); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: #f7bd5f; border-color: #f7bd5f; color: var(--petrol); }
.btn.line { background: transparent; border-color: #5d7a7d; color: #fff; }
.btn.line:hover { border-color: #fff; background: var(--petrol-2); color: #fff; }
.btn.dark { background: var(--petrol); border-color: var(--petrol); color: #fff; }
.btn.dark:hover { background: var(--petrol-2); color: #fff; }
.btn.sm { min-height: 38px; padding: 0 14px; }

/* Home hero */
.hero { padding: 56px 0 72px; background: var(--petrol); color: #fff; }
.hero-in { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 56px; align-items: center; }
.lede { font-size: 1.2rem; color: var(--on-dark); max-width: 32em; }
.price { margin: 0; color: var(--on-dark); }
.price strong { color: #fff; font-size: 1.35rem; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin: 28px 0 18px; }
@media (max-width: 900px) { .hero { padding: 40px 0 56px; } .hero-in { grid-template-columns: minmax(0, 1fr); gap: 40px; } }

/* Uptime board: hero and /status */
.uptime { margin: 0; background: var(--panel); color: var(--ink); border-radius: 10px; overflow: hidden; }
.hero .uptime { box-shadow: 0 0 0 1px #2a4c51, 0 24px 48px -28px #000; }
.uptime-head { display: flex; align-items: center; gap: 10px; padding: 16px 20px; border-bottom: 1px solid var(--rule); font-weight: 600; }
.pulse { flex: none; width: 12px; height: 12px; border-radius: 50%; background: var(--up); box-shadow: 0 0 0 0 rgba(47, 158, 102, .5); animation: pulse 2.4s ease-out infinite; }
@keyframes pulse { 70% { box-shadow: 0 0 0 9px rgba(47, 158, 102, 0); } 100% { box-shadow: 0 0 0 0 rgba(47, 158, 102, 0); } }
@media (prefers-reduced-motion: reduce) { .pulse { animation: none; } }
.service { padding: 14px 20px; border-bottom: 1px solid var(--rule); }
.service:last-of-type { border-bottom: 0; }
.service-line { display: flex; justify-content: space-between; gap: 12px; margin-bottom: 8px; }
.service-line span { color: var(--muted); font-size: .95rem; }
.bars { display: block; width: 100%; height: 30px; }
.bars .ok { fill: var(--up); }
.bars .slow { fill: var(--slow); }
.bars .bad { fill: var(--down); }
.bars-scale { display: flex; justify-content: space-between; margin-top: 4px; color: var(--muted); font-size: .8rem; }
.uptime figcaption { padding: 12px 20px; background: #f1f4f3; color: var(--muted); font-size: .9rem; border-top: 1px solid var(--rule); }

/* Sections */
.band { padding: 72px 0; }
.band + .band { border-top: 1px solid var(--rule); }
.band.white { background: var(--panel); }
.intro { max-width: 38em; margin-bottom: 36px; }
.intro p { color: var(--muted); font-size: 1.1rem; margin: 0; }
.included { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 56px; margin: 0; max-width: 980px; }
.included div { display: grid; grid-template-columns: 26px minmax(0, 1fr); gap: 2px 12px; padding: 18px 0; border-top: 1px solid var(--rule); }
.included svg { margin-top: 3px; }
.included dt { font-weight: 600; }
.included dd { grid-column: 2; margin: 0; color: var(--muted); }
.steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin: 0; padding: 0; list-style: none; counter-reset: step; }
.steps li { position: relative; padding-left: 52px; counter-increment: step; }
.steps li::before { content: counter(step); position: absolute; left: 0; top: -2px; width: 36px; height: 36px; display: grid; place-items: center;
  border: 2px solid var(--petrol); border-radius: 6px; font-weight: 600; }
.steps p { margin: 0; color: var(--muted); }
@media (max-width: 820px) { .included, .steps { grid-template-columns: minmax(0, 1fr); gap: 0 0; } .steps { gap: 28px; } }
.cta { padding: 56px 0; background: var(--amber); color: var(--petrol); }
.cta-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px; }
.cta h2 { margin-bottom: .25em; }
.cta p { margin: 0; max-width: 36em; }

/* Inner pages */
.page-head { padding: 48px 0 44px; background: var(--petrol); color: #fff; }
.page-head p { max-width: 38em; color: var(--on-dark); font-size: 1.15rem; margin: 0; }
.body { padding: 56px 0 80px; }
.prose { max-width: 40em; }
.prose h2 { font-size: 1.4rem; margin-top: 1.6em; }
.prose h2:first-child { margin-top: 0; }
.spaced { margin-top: 40px; }

/* Plans */
.plans { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1px solid var(--rule); border-radius: 10px; background: var(--panel); overflow: hidden; }
.plan { padding: 28px 26px 30px; display: flex; flex-direction: column; }
.plan + .plan { border-left: 1px solid var(--rule); }
.plan.pick { background: #fff8ec; box-shadow: inset 0 4px 0 var(--amber); }
.plan h2 { font-size: 1.35rem; margin-bottom: .2em; }
.plan .for { color: var(--muted); min-height: 3.2em; }
.plan .cost { margin: 8px 0 2px; font-size: 2.4rem; font-weight: 600; line-height: 1; }
.plan .cost small { font-size: 1rem; font-weight: 400; color: var(--muted); }
.plan .bill { color: var(--muted); font-size: .9rem; margin-bottom: 18px; }
.plan ul { margin: 0 0 24px; padding: 0; list-style: none; flex: 1; }
.plan li { padding: 7px 0; border-top: 1px dashed var(--rule); }
.plan .btn { align-self: flex-start; }
@media (max-width: 880px) { .plans { grid-template-columns: minmax(0, 1fr); } .plan + .plan { border-left: 0; border-top: 1px solid var(--rule); } .plan .for { min-height: 0; } }
.faq { max-width: 46em; margin-top: 64px; }
.faq h2 { margin-bottom: .8em; }
.faq dt { font-weight: 600; margin-top: 1.4em; }
.faq dd { margin: .3em 0 0; color: var(--muted); }

/* Status page */
.status-grid { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: 48px; align-items: start; }
.status-grid .uptime { border: 1px solid var(--rule); }
.log { margin: 0; padding: 0; list-style: none; }
.log li { padding: 16px 0; border-top: 1px solid var(--rule); }
.log h3 { font-size: 1.05rem; margin-bottom: .2em; }
.log p { margin: 0; color: var(--muted); font-size: .95rem; }
.log .when { display: block; color: var(--muted); font-size: .875rem; margin-bottom: 4px; }
.tag { display: inline-block; padding: 1px 8px; border-radius: 4px; font-size: .8rem; font-weight: 600; background: #e3f2ea; color: #1d6b44; }
.tag.plan-tag { background: #fdf0d9; color: #7a4d06; }
@media (max-width: 880px) { .status-grid { grid-template-columns: minmax(0, 1fr); } }

/* Help and contact */
.articles { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px 56px; max-width: 1000px; }
.articles article { padding-top: 18px; border-top: 2px solid var(--petrol); }
.articles h2 { font-size: 1.25rem; }
.articles p:last-child { margin-bottom: 0; }
.articles code { font-size: .95em; background: #eef2f1; padding: 1px 5px; border-radius: 4px; }
@media (max-width: 820px) { .articles { grid-template-columns: minmax(0, 1fr); } }
.lines { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0; max-width: 1000px; border-top: 2px solid var(--petrol); }
.lines div { padding: 22px 24px 4px 0; }
.lines h2 { font-size: 1.1rem; margin-bottom: .3em; }
.lines .num { display: block; font-size: 1.4rem; font-weight: 600; color: var(--ink); text-decoration: none; margin-bottom: 6px; }
.lines p { color: var(--muted); }
@media (max-width: 820px) { .lines { grid-template-columns: minmax(0, 1fr); } }

/* Footer */
.foot { background: var(--petrol); color: var(--on-dark); padding: 48px 0 28px; font-size: .95rem; }
.foot-in { display: grid; grid-template-columns: minmax(0, 2fr) repeat(3, minmax(0, 1fr)); gap: 32px; }
.foot h2 { font-size: .95rem; color: #fff; margin-bottom: .8em; }
.foot ul { list-style: none; margin: 0; padding: 0; }
.foot li + li { margin-top: .45em; }
.foot a { color: var(--on-dark); text-decoration: none; }
.foot a:hover { color: #fff; text-decoration: underline; }
.foot .brand { color: #fff; }
.foot-about p { margin: 12px 0 0; max-width: 26em; }
.legal { margin: 40px 0 0; padding-top: 20px; border-top: 1px solid #2a4c51; }
@media (max-width: 820px) { .foot-in { grid-template-columns: repeat(2, minmax(0, 1fr)); } .foot-about { grid-column: 1 / -1; } }

/* Control panel sign-in */
.panel-page { min-height: 100vh; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 28px;
  padding: 40px 20px; background: var(--petrol); }
.panel-page > .brand { color: #fff; max-width: 100%; }
.panel-box { width: min(100%, 400px); padding: 32px 30px; background: var(--panel); border-radius: 10px; }
.panel-box h1 { font-size: 1.7rem; margin-bottom: .2em; }
.panel-box .sub { color: var(--muted); margin: 0 0 8px; }
label { display: block; margin: 16px 0 6px; font-weight: 600; font-size: .95rem; }
input[type=text], input[type=password] { width: 100%; min-height: 44px; padding: 0 12px; border: 1px solid #a9b6b4; border-radius: 6px;
  background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--link); outline: 3px solid #cfe6e9; }
.panel-box button { width: 100%; margin-top: 24px; }
.form-msg { margin: 14px 0 0; padding: 12px 14px; border-radius: 6px; background: #fbe9e7; color: #8c2a22; }
.panel-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px 22px; color: var(--on-dark); font-size: .95rem; }
.panel-links a { color: var(--on-dark); }
.panel-links a:hover { color: #fff; }
.panel-links .ok { display: inline-flex; align-items: center; gap: 8px; }
.panel-links .ok::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--up); }

/* Errors */
.oops { padding: 96px 0 120px; }
.oops h1 { font-size: clamp(2rem, 4vw, 2.8rem); }
.oops p { max-width: 34em; color: var(--muted); font-size: 1.1rem; }
"""

# Each service's last 90 days (day 0 is 90 days ago): its slow days and the
# days part of it was down, matching the incidents listed on /status.
SERVICES = [
    ("Websites", "99.99%", {62, 74}, {31}),
    ("Email", "99.98%", {16, 83}, set()),
    ("Control panel", "100%", {31}, set()),
    ("DNS", "100%", set(), set()),
]


def bars(slow: set[int], down: set[int], days: int = 90) -> str:
    rects = []
    for day in range(days):
        state = "bad" if day in down else "slow" if day in slow else "ok"
        rects.append(f'<rect class="{state}" x="{day * 4}" y="0" width="3" height="30" rx="1"/>')
    return (f'<svg class="bars" width="{days * 4 - 1}" height="30" viewBox="0 0 {days * 4 - 1} 30" '
            f'preserveAspectRatio="none" aria-hidden="true">{"".join(rects)}</svg>')


def uptime_board(caption: str, scale: bool) -> str:
    rows = "".join(
        f'<div class="service"><div class="service-line"><strong>{name}</strong><span>{share} up</span></div>{bars(slow, down)}'
        + ('<div class="bars-scale"><span>90 days ago</span><span>Today</span></div>' if scale else "")
        + "</div>" for name, share, slow, down in SERVICES)
    return (f'<figure class="uptime" aria-label="Uptime of each service over the last 90 days">'
            f'<div class="uptime-head"><span class="pulse"></span>All services running normally</div>'
            f'{rows}<figcaption>{caption}</figcaption></figure>')


CHECK = ('<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><circle cx="9" cy="9" r="9" fill="#e3f2ea"/>'
         '<path d="m5 9.3 2.6 2.6L13 6.5" stroke="#1d6b44" stroke-width="2" fill="none"/></svg>')


def head(title: str, description: str) -> str:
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


def top(current: str) -> str:
    here = ' aria-current="page"'
    links = "".join(f'<a href="{url}"{here if url == current else ""}>{label}</a>' for label, url in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/">{MARK}<span>{NAME}</span></a>
    <nav class="links" aria-label="Main">{links}</nav>
    <div class="top-actions"><a class="btn line sm sales" href="/contact">Contact sales</a><a class="btn sm" href="/panel">Control panel</a></div>
  </div>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <div class="foot-about"><a class="brand" href="/">{MARK}<span>{NAME}</span></a>
        <p>Web hosting, email and domains for small businesses and the agencies that build their sites.</p></div>
      <div><h2>Hosting</h2><ul><li><a href="/plans">Plans and prices</a></li><li><a href="/status">Service status</a></li><li><a href="/panel">Control panel</a></li></ul></div>
      <div><h2>Support</h2><ul><li><a href="/help">Help articles</a></li><li><a href="/contact">Contact</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="/about">About</a></li><li><a href="/terms">Terms of service</a></li><li><a href="/privacy">Privacy</a></li></ul></div>
    </div>
    <p class="legal">&copy; {YEAR} {NAME}. All rights reserved.</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Web hosting, email and domains" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


INCLUDED = [
    ("Daily backups, kept 30 days", "Restore a single file or the whole site yourself from the control panel."),
    ("Free certificates", "Every site and subdomain is served over HTTPS, renewed automatically."),
    ("Email on your own domain", "Mailboxes with spam filtering, webmail and phone setup guides."),
    ("Staging copies", "Try a change on a private copy of your site, then publish it in one step."),
    ("Current PHP and databases", "Pick the PHP version per site. MySQL and PostgreSQL included."),
    ("Support from the people who run it", "Our support team are the engineers who look after the servers."),
]

HOME = f"""<section class="hero"><div class="wrap hero-in">
  <div>
    <h1>Hosting for websites that have to stay up</h1>
    <p class="lede">{NAME} runs websites, email and domains for small businesses and the agencies that build for them. Every plan has daily backups, free certificates and support from the people who run the servers.</p>
    <div class="actions"><a class="btn" href="/plans">Compare plans</a><a class="btn line" href="/status">Service status</a></div>
    <p class="price">Plans from <strong>$6</strong> a month, billed yearly.</p>
  </div>
  {uptime_board("Each bar is a day. Amber means slower than usual, red means part of a service was down.", scale=False)}
</div></section>
<section class="band white"><div class="wrap">
  <div class="intro"><h2>Included with every plan</h2><p>No add-ons to remember at checkout and no price that doubles at renewal.</p></div>
  <dl class="included">{"".join(f"<div>{CHECK}<dt>{t}</dt><dd>{d}</dd></div>" for t, d in INCLUDED)}</dl>
</div></section>
<section class="band"><div class="wrap">
  <div class="intro"><h2>Moving from another host?</h2><p>We move your sites and mailboxes for free, and nothing changes for your visitors until you're happy.</p></div>
  <ol class="steps">
    <li><h3>Send us access</h3><p>Share your old host's details through the control panel. We list everything we'll move and agree a date with you.</p></li>
    <li><h3>We copy and test</h3><p>Your sites run on our servers at a preview address so you can check every page before the switch.</p></li>
    <li><h3>Switch over</h3><p>We point your domain at the new servers. Email keeps arriving throughout.</p></li>
  </ol>
</div></section>
<section class="cta"><div class="wrap cta-in">
  <div><h2>Hosting a dozen sites or more?</h2><p>Agency plans put all your clients' sites in one control panel, with separate billing for each client.</p></div>
  <a class="btn dark" href="/contact">Talk to sales</a>
</div></section>"""

PLANS = [
    ("Starter", "One site for a small business or a personal project.", "6", "$8 billed monthly",
     ["1 website", "20 GB storage", "5 email accounts", "Daily backups, 30 days", "Free certificates", "Help by email and chat"], False),
    ("Business", "A handful of sites with busier traffic and staging.", "14", "$18 billed monthly",
     ["10 websites", "100 GB storage", "50 email accounts", "Daily backups, 30 days", "Staging copies", "Phone support"], True),
    ("Agency", "Many client sites, one control panel, separate invoices.", "39", "$49 billed monthly",
     ["Unlimited websites", "400 GB storage", "Unlimited email accounts", "Hourly backups, 30 days", "Client billing and access", "Priority phone support"], False),
]

FAQ = [
    ("Does the price go up when I renew?", "No. You renew at the price you signed up for as long as you stay on that plan."),
    ("Can I change plans later?", "Yes, up or down, from the control panel. We charge or credit the difference for the rest of your term."),
    ("Is there a contract?", "Monthly plans can be cancelled at any time. Yearly plans are refunded for the unused months if you cancel in the first 60 days."),
    ("Do you register domains?", "Yes. Domains are priced separately and renew at the same price every year. Privacy for your contact details is included."),
]


def plans_main() -> str:
    cards = "".join(
        f'<div class="plan{" pick" if pick else ""}"><h2>{name}</h2><p class="for">{who}</p>'
        f'<p class="cost">${cost}<small> a month</small></p><p class="bill">billed yearly, or {monthly}</p>'
        f'<ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>'
        f'<a class="btn{"" if pick else " dark"}" href="/contact">Choose {name}</a></div>'
        for name, who, cost, monthly, items, pick in PLANS)
    faq = "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in FAQ)
    return inner("Plans and prices", "Every plan includes backups, certificates, email and our support. Prices are per month and exclude tax.",
                 f'<div class="plans">{cards}</div><div class="faq"><h2>Questions about plans</h2><dl>{faq}</dl></div>')


INCIDENTS = [
    ("Earlier this month", "Email", "Delayed delivery for some mailboxes", "Incoming mail to one server was delayed for up to 38 minutes while a full disk was replaced. No mail was lost."),
    ("Last month", "Websites", "Slow pages on one server", "A customer site under heavy traffic slowed its neighbours for 22 minutes until it was moved to its own server."),
    ("Two months ago", "Websites", "Short outage during a network change", "Some sites were unreachable for 6 minutes when a network change was rolled back. We now make such changes one server at a time."),
]

STATUS = inner("Service status", "The current state of our hosting, email, control panel and DNS, and anything that went wrong recently.", f"""
<div class="status-grid">
  {uptime_board("Updated every minute from checks run in three locations.", scale=True)}
  <div>
    <h2>Scheduled maintenance</h2>
    <ul class="log"><li><span class="when">Next Sunday, 2 am to 4 am Eastern</span><h3>Database server upgrades <span class="tag plan-tag">Planned</span></h3>
      <p>Databases on two servers will be unavailable for up to 5 minutes each during the window. Websites on them may show an error briefly.</p></li></ul>
    <h2 class="spaced">Recent incidents</h2>
    <ul class="log">{"".join(f'<li><span class="when">{when}</span><h3>{title} <span class="tag">Resolved</span></h3><p>{service}: {text}</p></li>' for when, service, title, text in INCIDENTS)}</ul>
  </div>
</div>""")

ARTICLES = [
    ("point-domain", "Point your domain at us", "If your domain is registered elsewhere, change its nameservers to the two shown on the <strong>Domains</strong> page of the control panel. Changes usually take effect within an hour, and can take up to a day."),
    ("email-setup", "Set up email on a phone or computer", "Use your full email address as the username. Incoming mail uses IMAP on port 993 and outgoing mail uses port 465, both with SSL. The server name is shown next to each mailbox in the control panel."),
    ("upload", "Upload files with SFTP", "Create an SFTP user under <strong>Files</strong> in the control panel, then connect with any SFTP program on port 22. Your site's files live in the <code>public</code> folder."),
    ("restore", "Restore a backup", "Open <strong>Backups</strong>, pick a day, then restore the whole site, its database, or single files. A restore makes a fresh backup first, so you can always go back."),
    ("certificates", "Certificates and HTTPS", "Certificates are issued automatically once your domain points at us. To send every visitor to the HTTPS address, switch on <strong>Always use HTTPS</strong> in the site's settings."),
    ("php", "Change a site's PHP version", "Each site has its own PHP version under <strong>Settings</strong>. Try a new version on a staging copy first: older plugins and themes may need updates."),
]

HELP = inner("Help articles", "Answers to the questions we're asked most. Can't find yours? Our support team is on chat and email around the clock.",
             '<div class="articles">' + "".join(
                 f'<article id="{anchor}"><h2>{title}</h2><p>{text}</p></article>' for anchor, title, text in ARTICLES) + "</div>")

ABOUT = inner(f"About {NAME}", "A small hosting company that runs its own servers and answers its own phone.", f"""<div class="prose">
<p>{NAME} hosts websites and email for small businesses, non-profits and the web agencies that build for them. Our servers run in two data centers in the United States and one in Europe, and our engineers look after every one of them.</p>
<h2>Why we're different</h2>
<p>We keep each server well below capacity, so one busy site doesn't slow down the others. We don't sell add-ons at checkout, and we don't raise the price when you renew.</p>
<p>When you contact support, you reach the engineers who run the platform. They can see the servers your site is on, and they can fix most problems while you're still talking to them.</p>
<h2>How we report problems</h2>
<p>Every outage, however short, goes on our <a href="/status">status page</a> with a plain account of what happened and what we changed so it doesn't happen again.</p>
</div>""")

CONTACT = inner("Contact us", "Support is open around the clock by chat and email. Phone lines are open weekdays, 8 am to 8 pm Eastern.", """<div class="lines">
  <div><h2>Sales</h2><a class="num" href="tel:+18005550162">1-800-555-0162</a><p>Questions about plans, moving from another host, or hosting for an agency.</p></div>
  <div><h2>Support</h2><a class="num" href="tel:+18005550163">1-800-555-0163</a><p>Customers on the Business and Agency plans. Starter customers can reach us by chat in the control panel.</p></div>
  <div><h2>Billing</h2><a class="num" href="tel:+18005550164">1-800-555-0164</a><p>Invoices, refunds and changes to your account's payment details.</p></div>
</div>""")

PRIVACY = inner("Privacy policy", f"How {NAME} handles personal information.", f"""<div class="prose">
<p>This policy explains what personal information {NAME} collects, why, and what we do with it.</p>
<h2>Information we collect</h2>
<p>To run your account we keep your name, contact details, billing details and the domains you host with us. Our servers keep access logs for the sites we host: the visitor's address, the page asked for and the time. Logs are kept for 14 days unless you choose a longer period.</p>
<h2>Your sites and mailboxes</h2>
<p>The content of your sites, databases and mailboxes belongs to you. Our engineers access it only to provide the service or when you ask us to, and access is recorded.</p>
<h2>Sharing</h2>
<p>We share information only with the companies that process payments and register domains for us, and when the law requires it. We do not sell personal information.</p>
<h2>Your rights</h2>
<p>You can see and correct most of your information in the control panel. To ask for a copy of everything we hold, or for it to be deleted, call billing on <span class="nowrap">1-800-555-0164</span>.</p>
<p>Last updated March {YEAR}.</p>
</div>""")

TERMS = inner("Terms of service", f"The agreement between {NAME} and its customers.", f"""<div class="prose">
<p>These terms apply to all hosting, email and domain services provided by {NAME}. By using the services you agree to them.</p>
<h2>Your account</h2>
<p>You are responsible for your account and for everything hosted on it, including the actions of anyone you give access to. Keep your password safe and turn on two-step sign-in.</p>
<h2>Acceptable use</h2>
<p>You may not use the services for anything unlawful, to send unsolicited bulk email, to host malware or phishing pages, or in a way that harms other customers' sites. We may suspend a site that does, and will tell you why.</p>
<h2>Backups</h2>
<p>We back up every site daily, but you should keep your own copies of anything important. Our liability for lost data is limited to the fees you paid in the previous three months.</p>
<h2>Cancelling</h2>
<p>You can cancel at any time from the control panel. Your sites and mailboxes are kept for 14 days after cancellation, then deleted.</p>
<p>Last updated March {YEAR}.</p>
</div>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>The username or password is incorrect. After 5 failed attempts the account is locked for 15 minutes.</p>'
    return (head(f"Control panel | {NAME}", f"Sign in to the {NAME} control panel.") + f"""<body>
<main id="main" class="panel-page">
  <a class="brand" href="/">{MARK}<span>{NAME}</span></a>
  <form class="panel-box" method="post" action="/panel" data-demo>
    <h1>Control panel</h1>
    <p class="sub">Manage your sites, email, domains and billing.</p>
    {message.format(hidden="" if failed else " hidden")}
    <label for="user">Username or email</label>
    <input id="user" name="username" type="text" autocomplete="username" autocapitalize="none" spellcheck="false" required>
    <label for="password">Password</label>
    <input id="password" name="password" type="password" autocomplete="current-password" required>
    <button class="btn" type="submit">Sign in</button>
  </form>
  <nav class="panel-links" aria-label="Help"><a class="ok" href="/status">All services running normally</a><a href="/help">Help articles</a><a href="/contact">Forgotten your password?</a></nav>
</main>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", """<section class="oops"><div class="wrap">
<h1>Page not found</h1>
<p>There's nothing at this address. If you followed a link to a customer's site, the site may have moved to another host. Otherwise try the <a href="/">home page</a> or our <a href="/help">help articles</a>.</p>
</div></section>""")

UNAVAILABLE = (head(f"Back shortly | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back in a few minutes</h1>
<p>This website is being updated. Customer sites and email are not affected. Please try again shortly.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None, HOME, f"{NAME}: web hosting, email and domains for small businesses and agencies."),
    ("/plans", "plans.html", "Plans and prices", plans_main(), f"{NAME} hosting plans and prices."),
    ("/status", "status.html", "Service status", STATUS, f"The current status of {NAME} hosting, email, control panel and DNS."),
    ("/help", "help.html", "Help articles", HELP, f"Help with domains, email, SFTP, backups, certificates and PHP at {NAME}."),
    ("/about", "about.html", "About", ABOUT, f"About {NAME}."),
    ("/contact", "contact.html", "Contact us", CONTACT, f"Phone numbers for {NAME} sales, support and billing."),
    ("/privacy", "privacy.html", "Privacy policy", PRIVACY, f"{NAME} privacy policy."),
    ("/terms", "terms.html", "Terms of service", TERMS, f"{NAME} terms of service."),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="web-hosting",
        name="Web hosting",
        description="A small web host (hosting, email, domains), with a control panel sign-in and a status page. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/panel", "panel.html", signin(failed=False))
    site.login("/panel", "panel-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/status"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/panel"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("ibm-plex-sans-400", "ibm-plex-sans-600")
    return site
