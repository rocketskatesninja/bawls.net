"""A residential property manager: homes for rent, help for residents,
management for owners, and a resident and owner portal sign-in for the decoy
to record. Takes the site's name ({{site_name}}).

Look: a local business's site. Cool stone, charcoal and olive, Bitter (an OFL
slab serif, self-hosted) over the system sans, and the one memorable thing:
each home for rent drawn as a small line floor plan. No forms but sign-in (a
viewing is arranged by phone), no people, no addresses or building names,
phone numbers in the fictional 555-01xx range, and the equal housing
opportunity statement such sites carry."""

NAME = "{{site_name}}"
YEAR = "{{year}}"
OFFICE = ("1-888-555-0156", "tel:+18885550156")
REPAIRS = ("1-888-555-0157", "tel:+18885550157")
LEASING = ("1-888-555-0158", "tel:+18885550158")

NAV = [("Homes for rent", "/properties"), ("Residents", "/residents"), ("Owners", "/owners"),
       ("About", "/about"), ("Contact", "/contact")]

MARK = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true">'
        '<path d="M4 14 15 5l11 9v11a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z" fill="#4f5d23"/>'
        '<circle cx="15" cy="16" r="3.2" fill="none" stroke="#fff" stroke-width="2"/>'
        '<path d="M15 19.2V24M15 22h2.4" stroke="#fff" stroke-width="2"/></svg>')

CSS = """\
@font-face { font-family: "Bitter"; src: url(/assets/fonts/bitter-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Bitter"; src: url(/assets/fonts/bitter-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }

:root {
  --white: #fff; --ink: #23272b; --muted: #5d6266; --rule: #dcdfda; --stone: #eef0ec;
  --olive: #4f5d23; --olive-deep: #3c4719; --olive-soft: #e3e8d3; --brass-bg: #f5ecd7; --brass-ink: #6b4d10;
  --head: "Bitter", Georgia, serif;
  --body: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--white); color: var(--ink); font: 400 1.0625rem/1.6 var(--body); }
h1, h2, h3 { font-family: var(--head); font-weight: 700; line-height: 1.15; margin: 0 0 .5em; text-wrap: balance; }
h1 { font-size: clamp(2.1rem, 4.2vw, 3.2rem); }
h2 { font-size: clamp(1.55rem, 2.6vw, 2.05rem); }
h3 { font-size: 1.2rem; margin-bottom: .3em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--olive); text-underline-offset: .18em; }
a:hover { color: var(--olive-deep); }
:focus-visible { outline: 3px solid var(--olive); outline-offset: 2px; }
.wrap { max-width: 1160px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--white); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Utility bar */
.utility { background: var(--ink); color: #e4e6e2; font-size: .95rem; }
.utility-in { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 24px; padding-top: 8px; padding-bottom: 8px; }
.utility a { color: #fff; }

/* Header */
.top { background: var(--white); border-bottom: 1px solid var(--rule); }
.top-in { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 30px; min-height: 74px; }
.brand { display: flex; align-items: center; gap: 10px; min-width: 0; max-width: 340px; color: var(--ink); text-decoration: none; font: 700 1.25rem/1.15 var(--head); }
.brand svg { flex: none; }
.brand span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.links { display: flex; gap: 24px; margin-left: auto; }
.links a { color: var(--ink); text-decoration: none; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: var(--olive); text-decoration: underline; text-decoration-thickness: 2px; }
@media (max-width: 980px) {
  .top-in { padding-top: 14px; padding-bottom: 14px; }
  .links { order: 3; width: 100%; margin-left: 0; flex-wrap: wrap; gap: 6px 20px; }
}

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 46px; padding: 0 22px;
  border: 2px solid var(--olive); border-radius: 4px; background: var(--olive); color: #fff;
  font: 600 1rem/1 var(--body); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--olive-deep); border-color: var(--olive-deep); color: #fff; }
.btn.light { background: #fff; border-color: #fff; color: var(--ink); }
.btn.light:hover { background: var(--stone); border-color: var(--stone); color: var(--ink); }

/* Home: two ways in */
.hero { padding: 56px 0 64px; background: var(--stone); }
.hero h1 { max-width: 18em; }
.hero .lede { max-width: 36em; color: var(--muted); font-size: 1.2rem; margin-bottom: 32px; }
.paths { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
.path { display: grid; grid-template-columns: 56px minmax(0, 1fr); gap: 4px 18px; padding: 28px; border-radius: 6px; color: #fff; }
.path.for-renters { background: var(--olive); }
.path.for-owners { background: var(--ink); }
.path svg { grid-row: span 3; }
.path h2 { font-size: 1.5rem; margin: 0; }
.path p { margin: 0 0 14px; color: #e4e8dc; }
.path .btn { justify-self: start; }
@media (max-width: 820px) { .hero { padding: 40px 0 48px; } .paths { grid-template-columns: minmax(0, 1fr); } .path { grid-template-columns: minmax(0, 1fr); } .path svg { grid-row: auto; } }

/* Homes for rent */
.band { padding: 72px 0; }
.band.stone { background: var(--stone); }
.band-head { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 12px 32px; margin-bottom: 32px; }
.band-head h2 { margin: 0; }
.band-head p { margin: 6px 0 0; color: var(--muted); }
.homes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin: 0; padding: 0; list-style: none; }
.home { display: flex; flex-direction: column; border: 1px solid var(--rule); border-radius: 6px; background: var(--white); overflow: hidden; }
.plan { margin: 0; padding: 18px 22px 10px; background: #f7f8f5; border-bottom: 1px solid var(--rule); }
.plan svg { display: block; width: 100%; height: auto; }
.plan rect { fill: none; stroke: var(--ink); }
.plan .wall { stroke-width: 3.5; }
.plan .room { stroke-width: 1.2; }
.plan text { font: 600 9px var(--body); fill: var(--muted); text-anchor: middle; dominant-baseline: middle; }
.home-body { padding: 18px 22px 22px; display: flex; flex-direction: column; flex: 1; }
.home h3 { margin-bottom: .15em; }
.home .rent { font-size: 1.3rem; font-weight: 700; margin: 0 0 4px; color: var(--ink); flex: none; }
.rent small { font-size: .95rem; font-weight: 400; color: var(--muted); }
.facts { display: flex; flex-wrap: wrap; gap: 4px 16px; margin: 0 0 10px; padding: 0; list-style: none; color: var(--muted); font-size: .95rem; }
.home p { color: var(--muted); margin: 0 0 14px; flex: 1; }
.when { align-self: start; padding: 3px 10px; border-radius: 4px; background: var(--brass-bg); color: var(--brass-ink); font-size: .875rem; font-weight: 600; }
.when.now { background: var(--olive-soft); color: var(--olive-deep); }
@media (max-width: 960px) { .homes { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 620px) { .homes { grid-template-columns: minmax(0, 1fr); } }
.homes + .prose { margin-top: 56px; }
.trio { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px; }
.trio div { padding-top: 16px; border-top: 3px solid var(--olive); }
.trio p { margin: 0; color: var(--muted); }
@media (max-width: 820px) { .trio { grid-template-columns: minmax(0, 1fr); gap: 26px; } }
.owner-band { padding: 64px 0; background: var(--ink); color: #fff; }
.owner-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px 40px; }
.owner-in p { margin: 0; color: #cfd3cc; max-width: 36em; }

/* Inner pages */
.page-head { padding: 48px 0 40px; background: var(--stone); border-bottom: 1px solid var(--rule); }
.page-head p { max-width: 38em; color: var(--muted); font-size: 1.15rem; margin: 0; }
.body { padding: 52px 0 84px; }
.prose { max-width: 42em; }
.prose h2 { font-size: 1.45rem; margin-top: 1.6em; }
.prose h2:first-child { margin-top: 0; }
.prose ul { padding-left: 1.2em; }
.prose li + li { margin-top: .3em; }
.callout { margin: 0 0 28px; padding: 18px 20px; border-left: 4px solid var(--olive); background: var(--stone); }
.callout p { margin: 0; }
table.fees { width: 100%; max-width: 42em; border-collapse: collapse; margin: 0 0 1.4em; }
.fees th, .fees td { padding: 12px 0; text-align: left; border-bottom: 1px solid var(--rule); vertical-align: top; }
.fees thead th { color: var(--muted); font-weight: 400; font-size: .95rem; }
.fees td:last-child, .fees th:last-child { text-align: right; padding-left: 20px; }
.lines { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; max-width: 1000px; }
.lines div { padding: 22px; border: 1px solid var(--rule); border-radius: 6px; }
.lines h2 { font-size: 1.15rem; }
.lines .num { display: block; font-size: 1.3rem; font-weight: 700; color: var(--ink); text-decoration: none; margin-bottom: 6px; }
.lines p { margin: 0; color: var(--muted); }
@media (max-width: 820px) { .lines { grid-template-columns: minmax(0, 1fr); } }

/* Footer */
.foot { background: var(--stone); border-top: 1px solid var(--rule); padding: 44px 0 30px; font-size: .95rem; color: var(--muted); }
.foot-in { display: grid; grid-template-columns: minmax(0, 1.6fr) repeat(2, minmax(0, 1fr)); gap: 32px; }
.foot h2 { font-size: 1rem; color: var(--ink); }
.foot ul { list-style: none; margin: 0; padding: 0; }
.foot li + li { margin-top: .4em; }
.foot a { color: var(--muted); }
.foot a:hover { color: var(--olive); }
.foot-about p { margin: 12px 0 0; max-width: 28em; }
.legal { margin: 32px 0 0; padding-top: 18px; border-top: 1px solid var(--rule); }
@media (max-width: 760px) { .foot-in { grid-template-columns: minmax(0, 1fr); } }

/* Resident and owner portal */
.portal { min-height: 100vh; display: grid; grid-template-rows: auto 1fr auto; background: var(--stone); }
.portal-top { padding: 18px 24px; background: var(--white); border-bottom: 1px solid var(--rule); }
.portal-top .brand { max-width: 100%; }
.portal-main { display: grid; place-items: center; padding: 48px 20px; }
.portal-box { width: min(100%, 440px); padding: 32px 30px; background: var(--white); border: 1px solid var(--rule); border-radius: 6px; border-top: 4px solid var(--olive); }
.portal-box h1 { font-size: 1.75rem; margin-bottom: .2em; }
.portal-box .sub { color: var(--muted); }
label { display: block; margin: 16px 0 6px; font-weight: 600; }
input[type=email], input[type=password] { width: 100%; min-height: 46px; padding: 0 12px; border: 1px solid #aab0a8; border-radius: 4px;
  background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--olive); outline: 3px solid var(--olive-soft); }
.portal-box button { width: 100%; margin-top: 24px; }
.form-msg { margin: 14px 0 0; padding: 12px 14px; border-radius: 4px; background: #fbe9e7; color: #8c2a22; }
.portal-help { margin: 20px 0 0; color: var(--muted); font-size: .95rem; }
.portal-foot { padding: 16px 24px 28px; text-align: center; color: var(--muted); font-size: .95rem; }

/* Errors */
.oops { padding: 88px 0 120px; }
.oops p { max-width: 34em; color: var(--muted); font-size: 1.1rem; }
"""

# Homes for rent: (title, rent, beds, baths, square feet, availability, now?, note, plan rooms).
# Plan rooms are (x, y, width, height, label) inside a 200 x 140 outline.
HOMES = [
    ("Two-bedroom apartment", "1,450", "2 bedrooms", "1 bath", "850", "Available now", True,
     "Second floor, laundry in the building, one parking space.",
     [(4, 4, 90, 80, "Living"), (4, 84, 90, 52, "Kitchen"), (94, 4, 102, 56, "Bedroom"), (94, 60, 62, 76, "Bedroom"), (156, 60, 40, 76, "Bath")]),
    ("Three-bedroom house", "2,150", "3 bedrooms", "2 baths", "1,400", "From the 1st", False,
     "Fenced yard, garage, washer and dryer. Pets considered.",
     [(4, 4, 96, 70, "Living"), (4, 74, 66, 62, "Kitchen"), (70, 74, 30, 62, "Bath"), (100, 4, 96, 50, "Bedroom"), (100, 54, 50, 82, "Bedroom"), (150, 54, 46, 82, "Bedroom")]),
    ("Studio apartment", "925", "Studio", "1 bath", "480", "Available now", True,
     "Ground floor, close to shops and the bus line. Water included.",
     [(4, 4, 130, 132, "Living and sleeping"), (134, 4, 62, 70, "Kitchen"), (134, 74, 62, 62, "Bath")]),
    ("One-bedroom apartment", "1,175", "1 bedroom", "1 bath", "640", "Available now", True,
     "Top floor with an elevator, a balcony, and heat included.",
     [(4, 4, 110, 80, "Living"), (4, 84, 110, 52, "Kitchen"), (114, 4, 82, 80, "Bedroom"), (114, 84, 82, 52, "Bath")]),
    ("Two-bedroom townhouse", "1,650", "2 bedrooms", "1.5 baths", "1,050", "In two weeks", False,
     "Two floors, a patio, and one assigned parking space.",
     [(4, 4, 100, 74, "Living"), (4, 78, 100, 58, "Kitchen"), (104, 4, 92, 66, "Bedroom"), (104, 70, 60, 66, "Bedroom"), (164, 70, 32, 66, "Bath")]),
    ("Four-bedroom house", "2,600", "4 bedrooms", "2.5 baths", "1,900", "From the 15th", False,
     "Large kitchen, finished basement, two-car garage.",
     [(4, 4, 80, 66, "Living"), (4, 70, 80, 66, "Kitchen"), (84, 4, 62, 66, "Bedroom"), (146, 4, 50, 66, "Bedroom"), (84, 70, 56, 66, "Bedroom"), (140, 70, 56, 40, "Bedroom"), (140, 110, 56, 26, "Bath")]),
]


def floor_plan(rooms: list[tuple[int, int, int, int, str]]) -> str:
    parts = ['<rect class="wall" x="4" y="4" width="192" height="132"/>']
    for x, y, w, h, label in rooms:
        parts.append(f'<rect class="room" x="{x}" y="{y}" width="{w}" height="{h}"/>')
        short = "Bed" if label == "Bedroom" and w < 60 else label  # a narrow room's label must fit
        parts.append(f'<text x="{x + w / 2:g}" y="{y + h / 2:g}">{short}</text>')
    return (f'<figure class="plan"><svg width="200" height="140" viewBox="0 0 200 140" role="img" aria-label="Floor plan">'
            f'{"".join(parts)}</svg></figure>')


def home_card(home: tuple) -> str:
    title, rent, beds, baths, sqft, when, now, note, rooms = home
    return (f'<li class="home">{floor_plan(rooms)}<div class="home-body"><h3>{title}</h3>'
            f'<p class="rent">${rent}<small> a month</small></p>'
            f'<ul class="facts"><li>{beds}</li><li>{baths}</li><li>{sqft} sq ft</li></ul>'
            f'<p>{note}</p><span class="when{" now" if now else ""}">{when}</span></div></li>')


def path_icon(d: str) -> str:
    return (f'<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="28" fill="rgba(255,255,255,.12)"/>'
            f'<path d="{d}" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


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
<div class="utility"><div class="wrap utility-in">
  <span>Maintenance emergency? Call <a class="nowrap" href="{REPAIRS[1]}">{REPAIRS[0]}</a>, day or night.</span>
  <a href="/portal">Resident and owner portal</a>
</div></div>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/">{MARK}<span>{NAME}</span></a>
    <nav class="links" aria-label="Main">{links}</nav>
  </div>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <div class="foot-about"><a class="brand" href="/">{MARK}<span>{NAME}</span></a>
        <p>Residential property management: apartments, townhouses and family homes.</p></div>
      <div><h2>Residents</h2><ul><li><a href="/properties">Homes for rent</a></li><li><a href="/residents">Rent and repairs</a></li><li><a href="/portal">Resident portal</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="/owners">For owners</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li></ul></div>
    </div>
    <p class="legal">&copy; {YEAR} {NAME}. We are committed to equal housing opportunity and do business in accordance with fair housing law.</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Homes for rent and property management" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


HOUSE = "M14 27 28 15l14 12v14H14zM24 41v-8h8v8"
KEY = "M22 30a7 7 0 1 1 5-2l11 11v4h-4v-3h-3v-3h-3l-2-2a7 7 0 0 1-4-5zM20 26h.01"

HOME = f"""<section class="hero"><div class="wrap">
  <h1>Good homes to rent, and rentals looked after properly</h1>
  <p class="lede">{NAME} manages apartments, townhouses and family homes for their owners, and looks after the people who live in them.</p>
  <div class="paths">
    <div class="path for-renters">{path_icon(HOUSE)}<h2>Looking for a home?</h2><p>See what's available now, then call us to arrange a viewing.</p><a class="btn light" href="/properties">Homes for rent</a></div>
    <div class="path for-owners">{path_icon(KEY)}<h2>Own a rental?</h2><p>We find tenants, collect rent, handle repairs and send you a clear statement every month.</p><a class="btn light" href="/owners">How we manage</a></div>
  </div>
</div></section>
<section class="band"><div class="wrap">
  <div class="band-head"><div><h2>Available soon</h2><p>Call leasing on <a class="nowrap" href="{LEASING[1]}">{LEASING[0]}</a> to arrange a viewing.</p></div><a href="/properties">All homes for rent</a></div>
  <ul class="homes">{"".join(home_card(h) for h in HOMES[:3])}</ul>
</div></section>
<section class="band stone"><div class="wrap">
  <h2>Already a resident?</h2>
  <div class="trio">
    <div><h3>Pay rent</h3><p>Pay online through the resident portal, set up automatic payments, or pay by check at the office.</p></div>
    <div><h3>Request a repair</h3><p>Report it in the portal with a photo. We'll confirm within one business day and schedule a visit.</p></div>
    <div><h3>Emergencies</h3><p>No heat, a leak or no power? Call <a class="nowrap" href="{REPAIRS[1]}">{REPAIRS[0]}</a> at any hour.</p></div>
  </div>
</div></section>
<section class="owner-band"><div class="wrap owner-in">
  <div><h2>No fee while your home is empty</h2><p>We charge 8% of the rent we collect, so we only earn when you do. No markup on repairs, ever.</p></div>
  <a class="btn light" href="/owners">Management for owners</a>
</div></section>"""

PROPERTIES = inner("Homes for rent", f"Every home is inspected and cleaned before a new resident moves in. Call leasing on {LEASING[0]} to arrange a viewing.",
                   '<ul class="homes">' + "".join(home_card(h) for h in HOMES) + "</ul>"
                   + '<div class="prose"><h2>Applying</h2><p>After your viewing we\'ll send you a link to apply. We consider every application on the same criteria: income of about three times the rent, rental history, and a background check. Applications are free.</p></div>')

RESIDENTS = inner("Residents", "Paying rent, getting repairs done, and what to do in an emergency.", f"""<div class="prose">
<div class="callout"><p><strong>Smell gas?</strong> Leave the home straight away, then call the gas company's emergency line or your local emergency number from outside.</p></div>
<h2>Paying rent</h2>
<p>Rent is due on the 1st of each month. Pay through the <a href="/portal">resident portal</a> by bank transfer or card, set up automatic payments, or bring a check to the office. A late fee applies after the 5th, as set out in your lease.</p>
<h2>Repairs</h2>
<p>Report repairs through the resident portal, with a photo if you can. We confirm within one business day and arrange a time with you. Our contractors carry identification and always arrange visits in advance, except in an emergency.</p>
<h2>Emergencies, any hour</h2>
<p>Call <a class="nowrap" href="{REPAIRS[1]}">{REPAIRS[0]}</a> for anything that can't wait: no heat in cold weather, water leaking, no power, a sewage backup, or a door or window that won't lock.</p>
<h2>Renewing or moving out</h2>
<p>We'll contact you about 90 days before your lease ends. If you're moving out, please give us 60 days' notice in writing through the portal. We inspect the home with you, and return your deposit with an itemized statement within the time the law allows.</p>
</div>""")

FEE_ROWS = [
    ("Monthly management", "8% of rent collected"),
    ("Finding a new tenant", "Half of one month's rent"),
    ("Lease renewal", "$150"),
    ("While the home is empty", "No fee"),
    ("Repairs", "Contractor's price, no markup"),
]

OWNERS = inner("Management for owners", "We look after rental homes as if they were our own, and keep you informed without bothering you.", f"""<div class="prose">
<h2>What we do</h2>
<ul><li>Price your home, advertise it, and show it to applicants</li><li>Screen applicants on the same criteria every time, in line with fair housing law</li><li>Prepare the lease and handle move-in and move-out inspections</li><li>Collect rent and follow up late payments</li><li>Arrange repairs with insured contractors, and ask you first for anything over an agreed amount</li><li>Inspect the home every year, with photos</li><li>Send a monthly statement and a year-end summary for your taxes</li></ul>
<h2>Fees</h2>
<table class="fees"><thead><tr><th>Service</th><th>Fee</th></tr></thead>
<tbody>{"".join(f"<tr><td>{s}</td><td>{f}</td></tr>" for s, f in FEE_ROWS)}</tbody></table>
<p>Management agreements run month to month after the first year, with 30 days' notice to end them.</p>
<h2>Talk to us</h2>
<p>Call the office on <a class="nowrap" href="{OFFICE[1]}">{OFFICE[0]}</a>. We'll visit your home, suggest a rent, and tell you what, if anything, needs doing before it's let.</p>
</div>""")

ABOUT = inner(f"About {NAME}", "A local property manager for homes of every size.", f"""<div class="prose">
<p>{NAME} manages several hundred rental homes for individual owners: apartments, townhouses and family houses. Many of our owners have one or two properties; some have dozens.</p>
<h2>How we work</h2>
<p>Every home has a property manager who knows it, its owner and its residents. When something goes wrong, residents call one number, day or night, and someone who can help answers.</p>
<p>We keep homes in good repair because it's fair to residents and it protects owners' investments. Good homes keep good residents, and that's better for everyone.</p>
<h2>Fair housing</h2>
<p>We are committed to equal housing opportunity. We apply the same criteria to every applicant and never discriminate on any basis protected by law.</p>
</div>""")

CONTACT = inner("Contact", "The office is open weekdays from 9 am to 5 pm. The maintenance line answers at any hour.", f"""<div class="lines">
  <div><h2>Maintenance, any hour</h2><a class="num" href="{REPAIRS[1]}">{REPAIRS[0]}</a><p>Emergencies, day or night. For anything that can wait, use the resident portal.</p></div>
  <div><h2>Leasing</h2><a class="num" href="{LEASING[1]}">{LEASING[0]}</a><p>To arrange a viewing or ask about a home for rent.</p></div>
  <div><h2>Office</h2><a class="num" href="{OFFICE[1]}">{OFFICE[0]}</a><p>Owners, rent payments, and everything else.</p></div>
</div>""")

PRIVACY = inner("Privacy policy", f"How {NAME} handles personal information.", f"""<div class="prose">
<p>This policy explains what personal information we collect from applicants, residents and owners, and how we use it.</p>
<h2>Information we collect</h2>
<p>From applicants: contact details, income, rental history, and the results of background checks you authorize. From residents and owners: contact details, payment details, and records of rent, repairs and inspections.</p>
<p>This website keeps standard server logs (the address your request came from, the page and the time) for security, for 30 days.</p>
<h2>How we use it</h2>
<p>To assess applications, manage leases and properties, collect rent and pay owners, and meet our legal obligations. We do not sell personal information.</p>
<h2>Sharing</h2>
<p>We share information with a home's owner, with contractors who need to reach you about a repair, with screening and payment providers, and when the law requires it.</p>
<h2>Your rights</h2>
<p>You may ask for a copy of the personal information we hold about you, or ask us to correct it. Call the office on <span class="nowrap">{OFFICE[0]}</span>.</p>
<p>Last updated February {YEAR}.</p>
</div>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>That email and password don\'t match an account. Check them and try again.</p>'
    return (head(f"Resident and owner portal | {NAME}", f"Sign in to the {NAME} resident and owner portal.") + f"""<body class="portal">
<div class="portal-top"><a class="brand" href="/">{MARK}<span>{NAME}</span></a></div>
<main id="main" class="portal-main">
  <form class="portal-box" method="post" action="/portal" data-demo>
    <h1>Resident and owner portal</h1>
    <p class="sub">Pay rent, request repairs, and see statements.</p>
    {message.format(hidden="" if failed else " hidden")}
    <label for="email">Email</label>
    <input id="email" name="email" type="email" autocomplete="username" required>
    <label for="password">Password</label>
    <input id="password" name="password" type="password" autocomplete="current-password" required>
    <button class="btn" type="submit">Sign in</button>
    <p class="portal-help">Your invitation to the portal comes with your lease or management agreement. Locked out? Call the office on <a class="nowrap" href="{OFFICE[1]}">{OFFICE[0]}</a>.</p>
  </form>
</main>
<p class="portal-foot">Maintenance emergency? Call <a class="nowrap" href="{REPAIRS[1]}">{REPAIRS[0]}</a>, day or night.</p>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", """<section class="oops"><div class="wrap">
<h1>Page not found</h1>
<p>That page isn't here. If you were looking at a home, it may have been rented: see the <a href="/properties">homes for rent</a> now.</p>
</div></section>""")

UNAVAILABLE = (head(f"Back shortly | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back shortly</h1>
<p>Our website is being updated. For a maintenance emergency, call <a class="nowrap" href="{REPAIRS[1]}">{REPAIRS[0]}</a>.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None, HOME, f"{NAME}: homes for rent and residential property management."),
    ("/properties", "properties.html", "Homes for rent", PROPERTIES, f"Apartments, townhouses and houses for rent from {NAME}."),
    ("/residents", "residents.html", "Residents", RESIDENTS, f"Paying rent, repairs and emergencies for {NAME} residents."),
    ("/owners", "owners.html", "Management for owners", OWNERS, f"Property management services and fees for owners."),
    ("/about", "about.html", "About", ABOUT, f"About {NAME}."),
    ("/contact", "contact.html", "Contact", CONTACT, f"Phone numbers for {NAME} maintenance, leasing and the office."),
    ("/privacy", "privacy.html", "Privacy policy", PRIVACY, f"{NAME} privacy policy."),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="property-management",
        name="Property management",
        description="A residential property manager (homes for rent, residents, owners), with a resident and owner portal sign-in. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/portal", "portal.html", signin(failed=False))
    site.login("/portal", "portal-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/properties"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/portal"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("bitter-400", "bitter-700")
    return site
