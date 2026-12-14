"""A managed IT provider for small offices: help desk, devices, network,
email, backups and security, with a client portal sign-in for the decoy to
record. Takes the site's name ({{site_name}}).

Look: cool white, near-black ink, patch-cable blue, and the help desk's own
status lights (green done, amber in progress) on the one memorable thing, the
ticket board in the hero. Archivo, an OFL grotesque, self-hosted. No forms but
sign-in, no people, no logos, phone numbers in the fictional 555-01xx range."""

NAME = "{{site_name}}"
YEAR = "{{year}}"
HELP_DESK = ("1-800-555-0148", "tel:+18005550148")

NAV = [("Services", "/services"), ("Support", "/support"), ("About", "/about"), ("Contact", "/contact")]

MARK = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true">'
        '<rect width="30" height="30" rx="7" fill="#2357d9"/>'
        '<path d="M9 10.5h12M9 10.5 15 20M21 10.5 15 20" stroke="#fff" stroke-width="2" fill="none"/>'
        '<circle cx="9" cy="10.5" r="3" fill="#fff"/><circle cx="21" cy="10.5" r="3" fill="#fff"/>'
        '<circle cx="15" cy="20" r="3" fill="#fff"/></svg>')

CSS = """\
@font-face { font-family: "Archivo"; src: url(/assets/fonts/archivo-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Archivo"; src: url(/assets/fonts/archivo-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }

:root {
  --bg: #f6f8fb; --panel: #fff; --ink: #111827; --slate: #4a5568; --rule: #dbe1ea;
  --cable: #2357d9; --cable-deep: #1a43ad; --wash: #e8eefb; --night: #0e1726;
  --done: #15803d; --work: #b45309; --wait: #64748b;
  --font: "Archivo", system-ui, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 400 1.0625rem/1.6 var(--font); }
h1, h2, h3 { font-weight: 700; line-height: 1.1; letter-spacing: -.015em; margin: 0 0 .5em; text-wrap: balance; }
h1 { font-size: clamp(2.2rem, 4.4vw, 3.4rem); }
h2 { font-size: clamp(1.6rem, 2.8vw, 2.2rem); }
h3 { font-size: 1.2rem; margin-bottom: .35em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--cable); text-underline-offset: .18em; }
a:hover { color: var(--cable-deep); }
:focus-visible { outline: 3px solid var(--cable); outline-offset: 2px; }
.wrap { max-width: 1160px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--panel); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Header */
.top { background: var(--panel); border-bottom: 1px solid var(--rule); }
.top-in { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 28px; min-height: 70px; }
.brand { display: flex; align-items: center; gap: 10px; min-width: 0; color: var(--ink); text-decoration: none; font-weight: 700; font-size: 1.2rem; }
.brand svg { flex: none; }
.top .brand { max-width: 330px; }
.brand span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.links { display: flex; gap: 24px; margin-right: auto; }
.links a { color: var(--ink); text-decoration: none; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: var(--cable); box-shadow: inset 0 -2px 0 var(--cable); }
.top-actions { display: flex; align-items: center; gap: 16px; }
.top-phone { color: var(--ink); font-weight: 700; text-decoration: none; white-space: nowrap; }
@media (max-width: 920px) {
  .top-in { padding-top: 12px; padding-bottom: 12px; }
  .brand { flex: 1 1 auto; }
  .links { order: 3; width: 100%; flex-wrap: wrap; gap: 6px 20px; }
}
@media (max-width: 560px) { .top-phone { display: none; } .links { gap: 4px 16px; } }

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 46px; padding: 0 22px;
  border: 2px solid var(--cable); border-radius: 999px; background: var(--cable); color: #fff;
  font: 700 1rem/1 var(--font); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--cable-deep); border-color: var(--cable-deep); color: #fff; }
.btn.quiet { background: transparent; color: var(--cable); }
.btn.quiet:hover { background: var(--wash); color: var(--cable-deep); }
.btn.sm { min-height: 38px; padding: 0 16px; }
.btn.light { background: #fff; border-color: #fff; color: var(--night); }
.btn.light:hover { background: var(--wash); border-color: var(--wash); color: var(--night); }

/* Home: hero and the help desk board */
.hero { padding: 64px 0 76px; background: linear-gradient(180deg, var(--panel), var(--bg)); }
.hero-in { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 56px; align-items: center; }
.lede { font-size: 1.2rem; color: var(--slate); max-width: 32em; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin: 28px 0 14px; }
.fine { color: var(--slate); font-size: .95rem; margin: 0; }
.board { margin: 0; background: var(--panel); border: 1px solid var(--rule); border-radius: 14px;
  box-shadow: 0 1px 0 var(--rule), 0 18px 40px -24px rgba(17, 24, 39, .35); overflow: hidden; }
.board-head { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 14px 20px;
  border-bottom: 1px solid var(--rule); font-weight: 700; }
.board-head span { color: var(--slate); font-weight: 400; font-size: .95rem; }
.board ol { margin: 0; padding: 0; list-style: none; }
.board li { display: grid; grid-template-columns: 12px minmax(0, 1fr) auto; gap: 4px 14px; align-items: baseline;
  padding: 13px 20px; border-bottom: 1px solid var(--rule); }
.led { width: 10px; height: 10px; border-radius: 50%; background: var(--wait); align-self: center; }
.done .led { background: var(--done); }
.work .led { background: var(--work); animation: blink 1.6s ease-in-out infinite; }
@keyframes blink { 50% { opacity: .35; } }
.ticket { min-width: 0; }
.ticket strong { display: block; font-weight: 400; }
.ticket small { color: var(--slate); font-size: .875rem; }
.state { font-size: .875rem; font-weight: 700; text-align: right; white-space: nowrap; }
.done .state { color: var(--done); }
.work .state { color: var(--work); }
.wait .state { color: var(--wait); }
.board figcaption { padding: 12px 20px; color: var(--slate); font-size: .9rem; background: var(--bg); }
@media (prefers-reduced-motion: reduce) { .work .led { animation: none; } }
@media (max-width: 560px) {
  .board li { grid-template-columns: 12px minmax(0, 1fr); padding: 12px 16px; }
  .board .led { align-self: start; margin-top: 7px; }
  .state { grid-column: 2; text-align: left; }
}
@media (max-width: 920px) { .hero { padding: 44px 0 60px; } .hero-in { grid-template-columns: minmax(0, 1fr); gap: 40px; } }

/* Sections */
.band { padding: 72px 0; border-top: 1px solid var(--rule); }
.band.white { background: var(--panel); }
.intro { max-width: 38em; margin-bottom: 36px; }
.intro p { color: var(--slate); font-size: 1.1rem; margin: 0; }
.areas { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px 40px; }
.areas div { padding-top: 16px; border-top: 2px solid var(--ink); }
.areas p { margin: 0; color: var(--slate); }
.steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin: 0; padding: 0; list-style: none; counter-reset: step; }
.steps li { counter-increment: step; }
.steps li::before { content: counter(step); display: grid; place-items: center; width: 44px; height: 44px; margin-bottom: 14px;
  border-radius: 50%; background: var(--wash); color: var(--cable); font-weight: 700; font-size: 1.2rem; }
.steps p { margin: 0; color: var(--slate); }
@media (max-width: 820px) { .areas, .steps { grid-template-columns: minmax(0, 1fr); gap: 28px; } }
.cta { padding: 64px 0; background: var(--night); color: #fff; }
.cta-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 28px; }
.cta h2 { margin-bottom: .3em; }
.cta p { margin: 0; color: #c9d3e3; max-width: 36em; }

/* Inner pages */
.page-head { padding: 56px 0 40px; background: var(--panel); border-bottom: 1px solid var(--rule); }
.page-head p { max-width: 38em; color: var(--slate); font-size: 1.15rem; margin: 0; }
.body { padding: 56px 0 80px; }
.rows { display: grid; gap: 0; max-width: 960px; }
.row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: 16px 48px; padding: 32px 0; border-bottom: 1px solid var(--rule); }
.row:first-child { padding-top: 0; }
.row h2 { font-size: 1.4rem; }
.row ul { margin: 0; padding-left: 1.2em; }
.row li + li { margin-top: .35em; }
@media (max-width: 760px) { .row { grid-template-columns: minmax(0, 1fr); } }
.prose { max-width: 40em; }
.spaced { margin-top: 56px; }
.prose h2 { font-size: 1.4rem; margin-top: 1.6em; }
table.priority { width: 100%; max-width: 960px; border-collapse: collapse; background: var(--panel); border: 1px solid var(--rule); margin: 8px 0 40px; }
.priority th, .priority td { padding: 14px 18px; text-align: left; border-bottom: 1px solid var(--rule); vertical-align: top; }
.priority th { font-size: .95rem; color: var(--slate); font-weight: 400; background: var(--bg); }
.priority td:first-child { font-weight: 700; white-space: nowrap; }
@media (max-width: 640px) {
  .priority thead { display: none; }
  .priority tr { display: block; padding: 12px 16px; border-bottom: 1px solid var(--rule); }
  .priority td { display: block; padding: 0; border: 0; }
  .priority td + td { color: var(--slate); margin-top: 2px; }
}
.lines { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px; max-width: 960px; }
.lines div { padding: 22px; background: var(--panel); border: 1px solid var(--rule); border-radius: 12px; }
.lines h2 { font-size: 1.15rem; }
.lines .num { display: block; font-size: 1.35rem; font-weight: 700; color: var(--ink); text-decoration: none; margin-bottom: 6px; }
.lines p { margin: 0; color: var(--slate); }
@media (max-width: 820px) { .lines { grid-template-columns: minmax(0, 1fr); } }

/* Footer */
.foot { background: var(--panel); border-top: 1px solid var(--rule); padding: 48px 0 28px; font-size: .95rem; }
.foot-in { display: grid; grid-template-columns: minmax(0, 2fr) repeat(3, minmax(0, 1fr)); gap: 32px; }
.foot h2 { font-size: .95rem; margin-bottom: .8em; }
.foot ul { list-style: none; margin: 0; padding: 0; }
.foot li + li { margin-top: .45em; }
.foot a { color: var(--slate); text-decoration: none; }
.foot a:hover { color: var(--cable); text-decoration: underline; }
.foot-about p { color: var(--slate); margin: 12px 0 0; max-width: 26em; }
.foot .brand { color: var(--ink); }
.legal { margin: 40px 0 0; color: var(--slate); }
@media (max-width: 820px) { .foot-in { grid-template-columns: repeat(2, minmax(0, 1fr)); } .foot-about { grid-column: 1 / -1; } }

/* Client portal sign-in */
.portal { min-height: 100vh; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
.portal-side { padding: 48px; background: var(--night); color: #fff; display: flex; flex-direction: column; justify-content: space-between; gap: 40px; }
.portal-side .brand { color: #fff; }
.portal-side .brand span { white-space: normal; }
.portal-side h2 { font-size: 1.6rem; max-width: 14em; }
.portal-side p { color: #c9d3e3; max-width: 26em; }
.portal-side a { color: #fff; }
.portal-main { display: grid; place-items: center; padding: 48px 24px; background: var(--panel); }
.portal form { width: min(100%, 380px); }
.portal h1 { font-size: 2rem; }
label { display: block; margin: 16px 0 6px; font-weight: 700; font-size: .95rem; }
input[type=email], input[type=password] { width: 100%; min-height: 46px; padding: 0 14px; border: 1px solid #b8c2d1; border-radius: 10px;
  background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--cable); outline: 3px solid var(--wash); }
.check { display: flex; align-items: center; gap: 8px; font-weight: 400; }
.portal button { width: 100%; margin-top: 22px; }
.form-msg { margin: 12px 0 0; padding: 12px 14px; border-radius: 10px; background: #fdecec; color: #8a1c1c; }
.portal-help { margin-top: 22px; color: var(--slate); font-size: .95rem; }
@media (max-width: 820px) { .portal { grid-template-columns: minmax(0, 1fr); } .portal-side { padding: 28px 24px; } .portal-side .pitch { display: none; } }

/* Errors */
.oops { padding: 96px 0 120px; }
.oops h1 { font-size: clamp(2rem, 4vw, 2.8rem); }
.oops p { max-width: 34em; color: var(--slate); font-size: 1.1rem; }
"""

TICKETS = [
    ("done", "Printer on the second floor shows as offline", "Front desk", "Fixed in 9 min"),
    ("work", "Shared drive is slow for the design team", "Studio", "Working, 23 min"),
    ("done", "Can't open attachments in email", "Sales", "Fixed in 4 min"),
    ("wait", "Laptop and accounts for a new starter", "Accounts", "Booked for Monday"),
    ("work", "Wi-Fi drops in the large meeting room", "Operations", "On site, 41 min"),
]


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
    <div class="top-actions"><a class="top-phone" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a><a class="btn quiet sm" href="/portal">Client portal</a></div>
  </div>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <div class="foot-about"><a class="brand" href="/">{MARK}<span>{NAME}</span></a>
        <p>IT support and management for offices of 10 to 150 people.</p></div>
      <div><h2>Services</h2><ul><li><a href="/services">What we look after</a></li><li><a href="/support">Getting help</a></li><li><a href="/portal">Client portal</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
      <div><h2>Legal</h2><ul><li><a href="/privacy">Privacy</a></li></ul></div>
    </div>
    <p class="legal">&copy; {YEAR} {NAME}. Help desk <a class="nowrap" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a>.</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Managed IT support for small offices" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


def rows(items: list[tuple[str, str]]) -> str:
    return '<div class="rows">' + "".join(
        f'<div class="row"><h2>{title}</h2><div>{text}</div></div>' for title, text in items) + "</div>"


def ul(*items: str) -> str:
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


CTA = f"""<section class="cta"><div class="wrap cta-in">
  <div><h2>Find out what's running in your office</h2><p>Book a free assessment. A technician visits, lists every computer, account and network device, and tells you plainly what needs attention.</p></div>
  <a class="btn light" href="/contact">Book an assessment</a>
</div></section>"""

BOARD = "".join(
    f'<li class="{state}"><span class="led"></span><span class="ticket"><strong>{title}</strong><small>{team}</small></span>'
    f'<span class="state">{status}</span></li>' for state, title, team, status in TICKETS)

HOME = f"""<section class="hero"><div class="wrap hero-in">
  <div>
    <h1>Your office's IT department, without hiring one</h1>
    <p class="lede">{NAME} looks after the computers, network, email and backups of businesses with 10 to 150 people. When something breaks, you call and a technician answers.</p>
    <div class="actions"><a class="btn" href="{HELP_DESK[1]}">Call the help desk</a><a class="btn quiet" href="/services">See what we look after</a></div>
    <p class="fine">Help desk weekdays 7 am to 7 pm, and around the clock when everyone is stuck.</p>
  </div>
  <figure class="board" aria-label="An example morning at the help desk">
    <div class="board-head">Help desk <span>this morning</span></div>
    <ol>{BOARD}</ol>
    <figcaption>Half of all calls this month were answered within 40 seconds.</figcaption>
  </figure>
</div></section>
<section class="band white"><div class="wrap">
  <div class="intro"><h2>Everything with a plug or a password</h2><p>One monthly agreement covers the lot, so nobody in your office has to be the person who knows about computers.</p></div>
  <div class="areas">
    <div><h3>Help desk</h3><p>Phone, email or the client portal. A real technician, who already knows your setup.</p></div>
    <div><h3>Laptops and phones</h3><p>Set up, updated, encrypted and tracked from the day they arrive to the day they are wiped.</p></div>
    <div><h3>Network and Wi-Fi</h3><p>Firewalls, switches and access points, watched around the clock so problems are found first.</p></div>
    <div><h3>Email and files</h3><p>Mailboxes, shared drives and permissions that match how your teams actually work.</p></div>
    <div><h3>Backups</h3><p>Nightly copies kept off site, and a restore test every quarter so you know they work.</p></div>
    <div><h3>Security</h3><p>Sign-in protection, patching and staff training that stops the common attacks.</p></div>
  </div>
</div></section>
<section class="band"><div class="wrap">
  <div class="intro"><h2>How it starts</h2><p>Most offices are fully on board within a month, without a day of downtime.</p></div>
  <ol class="steps">
    <li><h3>A free assessment</h3><p>We visit, take stock of every device and account, and write up what we found.</p></li>
    <li><h3>Onboarding</h3><p>We document your setup, fix anything urgent, and install monitoring quietly in the background.</p></li>
    <li><h3>Ongoing support</h3><p>One monthly price per person. Call whenever you need us, and get a short report each month.</p></li>
  </ol>
</div></section>
{CTA}"""

SERVICES = inner("What we look after", f"{NAME} runs IT for the whole office, for a monthly price per person. Here is what that includes.", rows([
    ("Help desk", ul("Phone support from technicians who know your office", "Remote fixes on the call, with your permission each time", "On-site visits when something needs hands", "A client portal to follow every request")),
    ("Devices", ul("New laptops and phones set up and ready on day one", "Updates and patches applied on a schedule", "Disk encryption and remote wipe for lost devices", "An up-to-date list of what you own and who has it")),
    ("Network and Wi-Fi", ul("Firewall, switch and access point management", "Monitoring around the clock, with alerts to our team", "Guest Wi-Fi kept apart from the office network", "Internet line faults chased with your provider")),
    ("Email and files", ul("Mailbox, calendar and shared drive administration", "Starters and leavers handled the same day", "Permissions reviewed twice a year")),
    ("Backups and recovery", ul("Nightly backups of servers and cloud mailboxes", "Copies kept in a separate location", "A restore test every quarter, with the results in your report")),
    ("Security", ul("Two-step sign-in for every account", "Protection on every computer, checked daily", "Phishing training for staff, twice a year", "Help with insurance questionnaires")),
]))

PRIORITY = [
    ("Urgent", "Nobody can work: the internet is down, or email has stopped for everyone.", "15 minutes", "Until it is fixed, day or night"),
    ("High", "One person can't work: a laptop won't start, or someone is locked out.", "1 hour", "Business hours"),
    ("Normal", "Something isn't right but people can work around it.", "4 business hours", "Business hours"),
    ("Request", "A new starter, a software install, a change to permissions.", "Next business day", "Scheduled with you"),
]

SUPPORT = inner("Getting help", "Call us, write to us through the client portal, or ask your office's IT contact to log it for you.", f"""
<div class="lines">
  <div><h2>Call the help desk</h2><a class="num" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a><p>The fastest way for anything urgent. Weekdays 7 am to 7 pm; outside those hours the line reaches the engineer on call.</p></div>
  <div><h2>Use the client portal</h2><a class="num" href="/portal">Open the portal</a><p>Log a request, add screenshots, and follow its progress. Good for anything that can wait an hour.</p></div>
  <div><h2>Planned changes</h2><a class="num" href="/contact">Book a time</a><p>Office moves, new software and larger projects are planned with your account manager.</p></div>
</div>
<h2 class="spaced">How quickly we respond</h2>
<table class="priority">
  <thead><tr><th>Priority</th><th>For example</th><th>First response</th><th>We work on it</th></tr></thead>
  <tbody>{"".join(f"<tr><td>{p}</td><td>{e}</td><td>{r}</td><td>{w}</td></tr>" for p, e, r, w in PRIORITY)}</tbody>
</table>
<div class="prose">
  <h2>Before you call</h2>
  <ul>
    <li>Note what you were doing and any message on screen. A photo of the screen helps.</li>
    <li>Restart the computer if you can. It fixes more than you'd think, and we'd ask you to anyway.</li>
    <li>If several people have the same problem, one call is enough. We'll keep everyone posted.</li>
  </ul>
  <h2>When a technician connects to your computer</h2>
  <p>We always ask first, and you can see everything the technician does. If anyone claiming to be from {NAME} asks for your password or for remote access you didn't request, hang up and call the help desk number on this page.</p>
</div>""")

ABOUT = inner(f"About {NAME}", "We started out fixing computers for a handful of local offices. We still work the same way.", f"""<div class="prose">
<p>{NAME} provides IT support and management to small and mid-sized businesses: accountants, architects, clinics, charities, design studios and distributors. Most of our clients have between 10 and 150 people and no IT staff of their own.</p>
<p>Every client has a named account manager and a small team of technicians who get to know their office. When you call, the person who answers can usually see your setup, your history and the last thing we changed.</p>
<h2>How we work</h2>
<p>We would rather prevent a problem than bill for fixing it. That is why we charge a flat monthly price per person instead of by the hour, and why we spend so much time on monitoring, patching and backups that you never see.</p>
<p>We write things down. Every client gets documentation of their network and accounts that they own and can take with them, whether or not they stay with us.</p>
<h2>Working with us</h2>
<p>Agreements run month to month after the first year. There is no charge to leave, and we hand over everything the next provider needs.</p>
</div>""")

CONTACT = inner("Contact us", "The quickest way to reach us is by phone. We answer weekdays from 7 am to 7 pm.", f"""<div class="lines">
  <div><h2>Help desk</h2><a class="num" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a><p>For clients with a problem or a request. Urgent problems are answered around the clock.</p></div>
  <div><h2>New clients</h2><a class="num" href="tel:+18005550149">1-800-555-0149</a><p>To book a free assessment or ask what we would charge for your office.</p></div>
  <div><h2>Billing</h2><a class="num" href="tel:+18005550150">1-800-555-0150</a><p>Questions about an invoice or your agreement. Weekdays 9 am to 5 pm.</p></div>
</div>""")

PRIVACY = inner("Privacy policy", f"How {NAME} handles personal information.", f"""<div class="prose">
<p>This policy explains what personal information {NAME} collects, why, and what we do with it. It covers this website and the services we provide to our clients.</p>
<h2>Information we collect</h2>
<p>When you contact us we keep your name, your organisation and how to reach you. When we support a client, we handle the account details of their staff and any information their systems hold, only as needed to provide the service.</p>
<p>This website keeps standard server logs: the address your request came from, the page asked for and the time. They are used for security and kept for 30 days.</p>
<h2>How we use it</h2>
<p>To provide and bill for our services, to answer your questions, and to meet our legal obligations. We do not sell personal information or use it for advertising.</p>
<h2>Client data</h2>
<p>Information on our clients' systems belongs to our clients. Our technicians access it only to provide support, and access is logged.</p>
<h2>Your rights</h2>
<p>You may ask to see, correct or delete the personal information we hold about you. Call us on <span class="nowrap">1-800-555-0150</span> and we will respond within 30 days.</p>
<p>Last updated January {YEAR}.</p>
</div>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>That email and password don\'t match a portal account. Check them and try again.</p>'
    return (head(f"Client portal | {NAME}", f"Sign in to the {NAME} client portal.") + f"""<body>
<main id="main" class="portal">
  <div class="portal-side">
    <a class="brand" href="/">{MARK}<span>{NAME}</span></a>
    <div class="pitch"><h2>Requests, updates and reports in one place</h2>
      <p>Log a request, follow it from first call to fix, and read your monthly report.</p></div>
    <p>Something urgent? Call the help desk on <a class="nowrap" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a>.</p>
  </div>
  <div class="portal-main">
    <form method="post" action="/portal" data-demo>
      <h1>Client portal</h1>
      {message.format(hidden="" if failed else " hidden")}
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="username" required>
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <label class="check"><input type="checkbox" name="remember"> Keep me signed in on this computer</label>
      <button class="btn" type="submit">Sign in</button>
      <p class="portal-help">Forgotten your password, or need an account? Ask the help desk.</p>
    </form>
  </div>
</main>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", """<section class="oops"><div class="wrap">
<h1>That page isn't here</h1>
<p>The address may be mistyped, or the page has moved. Try the <a href="/">home page</a>, or <a href="/support">getting help</a> if you came here for support.</p>
</div></section>""")

UNAVAILABLE = (head(f"Back shortly | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back in a few minutes</h1>
<p>This site is down for scheduled maintenance. The help desk is open as usual on <a class="nowrap" href="{HELP_DESK[1]}">{HELP_DESK[0]}</a>.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None, HOME, f"{NAME}: managed IT support for offices of 10 to 150 people."),
    ("/services", "services.html", "Services", SERVICES, f"What {NAME} looks after: help desk, devices, network, email, backups and security."),
    ("/support", "support.html", "Getting help", SUPPORT, f"How to reach the {NAME} help desk, and how quickly we respond."),
    ("/about", "about.html", "About", ABOUT, f"About {NAME}."),
    ("/contact", "contact.html", "Contact", CONTACT, f"Phone numbers for the {NAME} help desk, new clients and billing."),
    ("/privacy", "privacy.html", "Privacy policy", PRIVACY, f"{NAME} privacy policy."),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="it-services",
        name="IT services",
        description="A managed IT provider for small offices, with a client portal sign-in. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/portal", "portal.html", signin(failed=False))
    site.login("/portal", "portal-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/support"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/portal"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("archivo-400", "archivo-700")
    return site
