"""A small software company: asset tracking and maintenance software for
operations teams. Ordinary enough to fit any made-up name, with a customer
sign-in for the decoy to record. Takes the site's name ({{site_name}}).

Look: label-stock white, green-black ink, fir green, and safety-tag yellow on
the one memorable thing (the asset tag in the hero). Barlow, an OFL typeface
drawn from industrial signage, self-hosted. No forms but sign-in, no people,
no logos, phone numbers in the fictional 555-01xx range."""

import hashlib

NAME = "{{site_name}}"
YEAR = "{{year}}"

NAV = [("Product", "/product"), ("Pricing", "/pricing"), ("Security", "/security"),
       ("Help", "/help"), ("About", "/about")]

MARK = ('<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true">'
        '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h9.6c.7 0 1.3.3 1.8.7l6.4 6.4a2.5 2.5 0 0 1 0 3.6l-8.3 8.3'
        'a2.5 2.5 0 0 1-3.6 0L4.7 16.8A2.5 2.5 0 0 1 4 15z" fill="#1e5245"/>'
        '<circle cx="9.6" cy="9.6" r="2.3" fill="#f0c419"/></svg>')

CSS = """\
@font-face { font-family: "Barlow"; src: url(/assets/fonts/barlow-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Barlow"; src: url(/assets/fonts/barlow-500.woff2) format("woff2"); font-weight: 500; font-display: swap; }
@font-face { font-family: "Barlow Semi Condensed"; src: url(/assets/fonts/barlow-semi-condensed-600.woff2) format("woff2"); font-weight: 600; font-display: swap; }

:root {
  --paper: #f4f6f3; --panel: #fff; --ink: #18211e; --steel: #56645f; --rule: #d3dad6;
  --fir: #1e5245; --fir-deep: #163d33; --tag: #f0c419; --late: #b3261e; --soon: #835a00;
  --head: "Barlow Semi Condensed", "Arial Narrow", sans-serif;
  --body: "Barlow", system-ui, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.0625rem/1.6 var(--body); font-variant-numeric: tabular-nums; }
h1, h2, h3 { font-family: var(--head); font-weight: 600; line-height: 1.08; margin: 0 0 .5em; text-wrap: balance; }
h1 { font-size: clamp(2.3rem, 4.6vw, 3.5rem); }
h2 { font-size: clamp(1.7rem, 3vw, 2.3rem); }
h3 { font-size: 1.3rem; line-height: 1.2; margin-bottom: .4em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--fir); text-underline-offset: .18em; }
a:hover { color: var(--fir-deep); }
:focus-visible { outline: 3px solid var(--tag); outline-offset: 2px; }
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--panel); padding: 8px 12px; }

/* Header */
.top { background: var(--panel); border-bottom: 1px solid var(--rule); }
.top-in { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 28px; min-height: 68px; }
.brand { display: flex; align-items: center; gap: 10px; min-width: 0; color: var(--ink); text-decoration: none; font: 600 1.3rem/1.1 var(--head); }
.brand svg { flex: none; }
.top .brand { max-width: 340px; }
.brand span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.links { display: flex; gap: 22px; margin-right: auto; }
.links a { color: var(--ink); text-decoration: none; font-weight: 500; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: var(--fir); text-decoration: underline; text-decoration-thickness: 2px; }
.top-actions { display: flex; gap: 10px; }
@media (max-width: 900px) {
  .top-in { padding-top: 12px; padding-bottom: 12px; }
  .brand { flex: 1 1 auto; }
  .links { order: 3; width: 100%; flex-wrap: wrap; gap: 6px 18px; }
}
@media (max-width: 560px) {
  .top-actions .demo { display: none; }
  .links { gap: 4px 14px; font-size: .95rem; }
  .screen thead { display: none; }
  .screen tr { display: block; padding: 12px 18px; border-bottom: 1px solid var(--rule); }
  .screen tr:last-child { border-bottom: 0; }
  .screen td { display: block; padding: 0; border: 0; white-space: normal; }
  .screen td + td { margin-top: 2px; color: var(--steel); }
  .screen td:last-child { margin-top: 6px; }
}

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 20px;
  border: 1px solid var(--fir); border-radius: 4px; background: var(--fir); color: #fff;
  font: 500 1rem/1 var(--body); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--fir-deep); color: #fff; }
.btn.quiet { background: transparent; color: var(--fir); }
.btn.quiet:hover { background: #e3ebe7; color: var(--fir-deep); }
.btn.sm { min-height: 38px; padding: 0 14px; }
.btn.yellow { background: var(--tag); border-color: var(--tag); color: var(--ink); }
.btn.yellow:hover { background: #ffd43b; color: var(--ink); }

/* Home: hero and the asset tag */
.hero { padding: 72px 0 84px; }
.hero-in { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); gap: 56px; align-items: center; }
.lede { font-size: 1.2rem; color: var(--steel); max-width: 34em; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin: 28px 0 16px; }
.fine { color: var(--steel); font-size: .95rem; margin: 0; }
.tag-card { justify-self: center; width: min(100%, 360px); margin: 12px 0 0; background: var(--panel);
  border: 2px solid var(--ink); border-radius: 10px; box-shadow: 8px 8px 0 var(--rule);
  transform: rotate(-2deg); transform-origin: 30px 26px; animation: hang 1.4s cubic-bezier(.2, .8, .25, 1) .2s both; }
@keyframes hang { 0% { transform: rotate(-11deg); } 60% { transform: rotate(.5deg); } 100% { transform: rotate(-2deg); } }
.tag-head { display: flex; align-items: center; gap: 12px; padding: 12px 16px; background: var(--tag);
  border-bottom: 2px solid var(--ink); border-radius: 8px 8px 0 0; font: 600 1.4rem/1 var(--head); }
.tag-hole { flex: none; width: 18px; height: 18px; border: 2px solid var(--ink); border-radius: 50%; background: var(--paper); }
.tag-body { margin: 0; padding: 6px 16px 2px; }
.tag-body div { display: flex; justify-content: space-between; gap: 16px; padding: 7px 0; border-bottom: 1px dashed var(--rule); }
.tag-body dt { color: var(--steel); }
.tag-body dd { margin: 0; font-weight: 500; text-align: right; }
.tag-body .due dd { color: var(--soon); }
.barcode { display: block; width: calc(100% - 32px); height: 46px; margin: 14px 16px 6px; }
.tag-card figcaption { padding: 0 16px 14px; color: var(--steel); font-size: .9rem; }
@media (max-width: 900px) { .hero { padding: 48px 0 64px; } .hero-in { grid-template-columns: minmax(0, 1fr); gap: 40px; } }

/* Sections */
.band { padding: 72px 0; border-top: 1px solid var(--rule); }
.band.white { background: var(--panel); }
.intro { max-width: 40em; margin-bottom: 40px; }
.intro p { color: var(--steel); font-size: 1.1rem; margin: 0; }
.steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin: 0; padding: 0; list-style: none; counter-reset: step; }
.steps li { padding-top: 18px; border-top: 3px solid var(--ink); counter-increment: step; }
.steps li::before { content: counter(step); display: block; margin-bottom: 10px; color: var(--fir); font: 600 2.6rem/1 var(--head); }
.steps p { margin: 0; color: var(--steel); }
.screen { margin: 0; background: var(--panel); border: 1px solid var(--rule); border-radius: 8px; overflow: hidden; }
.screen-bar { display: flex; justify-content: space-between; gap: 16px; padding: 12px 18px; border-bottom: 1px solid var(--rule); font-weight: 500; }
.screen-bar span { color: var(--steel); font-weight: 400; }
.table-scroll { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 12px 18px; border-bottom: 1px solid var(--rule); text-align: left; vertical-align: top; white-space: nowrap; }
th { background: #f8faf8; color: var(--steel); font-weight: 500; font-size: .95rem; }
tr:last-child td { border-bottom: 0; }
td small { display: block; color: var(--steel); font-size: .88rem; }
.status { display: inline-flex; align-items: center; gap: 7px; font-weight: 500; }
.status::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: currentColor; }
.late { color: var(--late); }
.soon { color: var(--soon); }
.ok { color: var(--fir); }
.screen-note { margin: 14px 0 0; color: var(--steel); font-size: .95rem; }
.kinds { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); border-top: 1px solid var(--rule); }
.kinds div { padding: 20px 20px 0 0; }
.kinds div + div { padding-left: 20px; border-left: 1px solid var(--rule); }
.kinds h3 { font-size: 1.15rem; }
.kinds p { margin: 0; color: var(--steel); font-size: .98rem; }
.cta { padding: 64px 0; background: var(--fir); color: #fff; }
.cta-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px; }
.cta h2 { margin: 0 0 .3em; }
.cta p { max-width: 36em; margin: 0; color: #d4e3dd; }
@media (max-width: 900px) {
  .steps { grid-template-columns: minmax(0, 1fr); gap: 28px; }
  .kinds { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .kinds div + div { padding-left: 0; border-left: 0; }
  .kinds div { padding-bottom: 8px; }
}
@media (max-width: 560px) { .kinds { grid-template-columns: minmax(0, 1fr); } }

/* Inner pages */
.page-head { padding: 56px 0 44px; background: var(--panel); border-bottom: 1px solid var(--rule); }
.page-head p { max-width: 40em; margin: 0; color: var(--steel); font-size: 1.15rem; }
.body { padding: 56px 0 72px; }
.rows { border-top: 1px solid var(--rule); }
.row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: 32px; padding: 32px 0; border-bottom: 1px solid var(--rule); }
.row h2 { margin: 0; font-size: 1.5rem; }
.row p:last-child, .row ul:last-child { margin-bottom: 0; }
.row ul { margin: 0 0 1em; padding-left: 1.2em; }
.row li { margin-bottom: .35em; }
@media (max-width: 760px) { .row { grid-template-columns: minmax(0, 1fr); gap: 10px; } }

.plans { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); background: var(--panel); border: 1px solid var(--rule); border-radius: 8px; }
.plan { display: flex; flex-direction: column; padding: 28px; }
.plan + .plan { border-left: 1px solid var(--rule); }
.plan.main { box-shadow: inset 0 5px 0 var(--fir); }
.plan h2 { margin-bottom: .25em; font-size: 1.6rem; }
.plan .for { min-height: 3.2em; color: var(--steel); }
.price { margin: 12px 0 4px; font: 600 2.6rem/1 var(--head); }
.price small { color: var(--steel); font: 400 1rem var(--body); }
.plan ul { flex: 1; margin: 18px 0 24px; padding: 0; list-style: none; }
.plan li { padding: 8px 0; border-top: 1px solid var(--rule); }
.plan .btn { align-self: flex-start; }
.note { margin: 16px 0 0; color: var(--steel); font-size: .95rem; }
@media (max-width: 900px) { .plans { grid-template-columns: minmax(0, 1fr); } .plan + .plan { border-left: 0; border-top: 1px solid var(--rule); } }
.faq { max-width: 760px; margin-top: 56px; }
details { border-bottom: 1px solid var(--rule); }
summary { padding: 16px 0; font-weight: 500; cursor: pointer; }
details p { color: var(--steel); }

.help { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 48px; align-items: start; }
.help nav { position: sticky; top: 20px; }
.help nav ul { margin: 0; padding: 0; list-style: none; border-left: 2px solid var(--rule); }
.help nav a { display: block; padding: 6px 14px; color: var(--ink); text-decoration: none; }
.help nav a:hover { color: var(--fir); text-decoration: underline; }
.article { max-width: 44em; margin-bottom: 28px; padding-bottom: 28px; border-bottom: 1px solid var(--rule); scroll-margin-top: 20px; }
.article h2 { font-size: 1.5rem; }
.article ol, .article ul { padding-left: 1.3em; }
.article li { margin-bottom: .4em; }
@media (max-width: 800px) { .help { grid-template-columns: minmax(0, 1fr); gap: 32px; } .help nav { position: static; } }

.lines { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; }
.lines div { padding-top: 16px; border-top: 3px solid var(--ink); }
.lines p { color: var(--steel); }
.phone { display: inline-block; margin: 2px 0 10px; color: var(--ink); font: 600 1.5rem/1.2 var(--head); text-decoration: none; }
.phone:hover { color: var(--fir); }
@media (max-width: 800px) { .lines { grid-template-columns: minmax(0, 1fr); } }

.prose { max-width: 44em; }
.prose h2 { margin-top: 1.6em; font-size: 1.45rem; }
.prose ul { padding-left: 1.2em; }
.updated { color: var(--steel); }
.nowrap { white-space: nowrap; }
.oops { padding: 96px 0; }
.oops p { max-width: 34em; color: var(--steel); font-size: 1.15rem; }

/* Sign-in */
.signin { display: grid; place-items: center; min-height: calc(100vh - 64px); padding: 48px 20px; }
.signin-box { width: min(100%, 400px); }
.signin-box .brand { justify-content: center; margin-bottom: 28px; font-size: 1.5rem; }
.signin-box .brand span { white-space: normal; text-align: center; }
.signin-box form { padding: 28px; background: var(--panel); border: 1px solid var(--rule); border-radius: 8px; }
.signin-box h1 { margin-bottom: 20px; font-size: 1.7rem; text-align: center; }
label { display: block; margin: 0 0 6px; font-weight: 500; }
input[type="email"], input[type="password"] { width: 100%; min-height: 44px; margin-bottom: 16px; padding: 8px 12px;
  background: #fff; color: var(--ink); border: 1px solid #93a19b; border-radius: 4px; font: inherit; }
input[type="email"]:focus, input[type="password"]:focus { outline: 3px solid var(--tag); outline-offset: 1px; border-color: var(--ink); }
.check { display: flex; align-items: center; gap: 8px; margin-bottom: 20px; font-weight: 400; }
.signin-box .btn { width: 100%; }
.form-msg { margin: 0 0 16px; padding: 10px 12px; border: 1px solid; border-radius: 4px; }
.form-msg.bad { color: var(--late); background: #fbeeed; border-color: #e7b7b3; }
.form-msg[hidden] { display: none; }
.signin-links { margin-top: 18px; text-align: center; font-size: .97rem; }
.signin-links p { margin: 0 0 .5em; color: var(--steel); }
.mini-foot { padding: 20px 24px; color: var(--steel); font-size: .92rem; text-align: center; }
.mini-foot a { color: var(--steel); }

/* Footer */
.foot { padding: 48px 0 28px; background: var(--panel); border-top: 1px solid var(--rule); }
.foot-in { display: grid; grid-template-columns: minmax(0, 2fr) repeat(4, minmax(0, 1fr)); gap: 28px; }
.foot-about p { max-width: 22em; margin-top: 12px; color: var(--steel); }
.foot h2 { margin: 0 0 10px; color: var(--steel); font: 500 .95rem/1.4 var(--body); }
.foot ul { margin: 0; padding: 0; list-style: none; }
.foot li { margin-bottom: 6px; }
.foot ul a { color: var(--ink); text-decoration: none; }
.foot ul a:hover { color: var(--fir); text-decoration: underline; }
.legal { margin-top: 36px; padding-top: 18px; border-top: 1px solid var(--rule); color: var(--steel); font-size: .92rem; }
@media (max-width: 860px) { .foot-in { grid-template-columns: repeat(2, minmax(0, 1fr)); } .foot-about { grid-column: 1 / -1; } }

@media (prefers-reduced-motion: reduce) { .tag-card { animation: none; } }
"""


def barcode(text: str, width: int = 240, height: int = 46) -> str:
    """A made-up barcode, the same every build: bars from a hash of text."""
    widths = [1 + b % 3 for b in hashlib.sha256(text.encode()).digest() * 2]
    bars, x, i = [], 4, 0
    while x < width - 8:
        w, gap = widths[i % len(widths)], widths[(i + 7) % len(widths)]
        bars.append(f'<rect x="{x}" y="0" width="{w}" height="{height}"/>')
        x += w + gap
        i += 1
    return (f'<svg class="barcode" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'preserveAspectRatio="none" fill="#18211e" aria-hidden="true">{"".join(bars)}</svg>')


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
    <div class="top-actions"><a class="btn quiet sm" href="/signin">Sign in</a><a class="btn sm demo" href="/contact">Book a demo</a></div>
  </div>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <div class="foot-about"><a class="brand" href="/">{MARK}<span>{NAME}</span></a>
        <p>Asset tracking and maintenance software for operations teams.</p></div>
      <div><h2>Product</h2><ul><li><a href="/product">Features</a></li><li><a href="/pricing">Pricing</a></li><li><a href="/security">Security</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
      <div><h2>Customers</h2><ul><li><a href="/signin">Sign in</a></li><li><a href="/help">Help center</a></li></ul></div>
      <div><h2>Legal</h2><ul><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li></ul></div>
    </div>
    <p class="legal">&copy; {YEAR} {NAME}. All rights reserved.</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Asset tracking and maintenance software" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


def rows(items: list[tuple[str, str]]) -> str:
    return '<div class="rows">' + "".join(
        f'<div class="row"><h2>{title}</h2><div>{text}</div></div>' for title, text in items) + "</div>"


CTA = """<section class="cta"><div class="wrap cta-in">
  <div><h2>Bring a list of your equipment</h2><p>In a 30-minute call we'll load a few of your assets and set up a maintenance schedule with you, so you see it working on your own gear.</p></div>
  <a class="btn yellow" href="/contact">Book a demo</a>
</div></section>"""

DUE = [
    ("AT-03390", "Electric forklift", "Warehouse 2", "250-hour service", "late", "Overdue by 2 days"),
    ("AT-01128", "CO2 fire extinguisher", "Main office, first floor", "Monthly inspection", "soon", "Due today"),
    ("AT-04217", "Air compressor, 50 gal", "Bay 3", "Drain tank, check filter", "soon", "Due Thursday"),
    ("AT-02954", "Box truck", "North yard", "Oil change at 5,000 mi", "ok", "Due Friday"),
    ("AT-05561", "Torque wrench set", "Tool room", "Calibration", "ok", "Due Friday"),
]

HOME = f"""<section class="hero"><div class="wrap hero-in">
  <div>
    <h1>Know where every asset is, and when it's due for service</h1>
    <p class="lede">{NAME} keeps one record for each machine, vehicle, tool and laptop your team relies on: where it is, who has it, and what maintenance it needs next.</p>
    <div class="actions"><a class="btn" href="/contact">Book a demo</a><a class="btn quiet" href="/product">See the product</a></div>
    <p class="fine">Plans start at $79 a month. <a href="/pricing">Compare plans</a></p>
  </div>
  <figure class="tag-card" aria-label="An example asset label">
    <div class="tag-head"><span class="tag-hole" aria-hidden="true"></span>Asset AT-04217</div>
    <dl class="tag-body">
      <div><dt>Item</dt><dd>Air compressor, 50 gal</dd></div>
      <div><dt>Location</dt><dd>Bay 3</dd></div>
      <div><dt>Assigned to</dt><dd>Maintenance crew B</dd></div>
      <div><dt>Last service</dt><dd>12 days ago</dd></div>
      <div class="due"><dt>Next service</dt><dd>Thursday</dd></div>
    </dl>
    {barcode("AT-04217")}
    <figcaption>Scan the label with any phone to open the record.</figcaption>
  </figure>
</div></section>

<section class="band white"><div class="wrap">
  <div class="intro"><h2>How it works</h2><p>Most teams are tracking their first assets on the day they start.</p></div>
  <ol class="steps">
    <li><h3>Label it</h3><p>Print labels from {NAME}, or use the barcodes already on your equipment. Each label opens the asset's record.</p></li>
    <li><h3>Track it</h3><p>Check items in and out, move them between sites, and see who had a tool last. Every change is logged with a time and a name.</p></li>
    <li><h3>Service it</h3><p>Schedule maintenance by date, hours of use or mileage. Work orders reach the right crew before anything is overdue.</p></li>
  </ol>
</div></section>

<section class="band"><div class="wrap">
  <div class="intro"><h2>The list your crews start the day with</h2><p>Everything due this week, with the overdue work at the top.</p></div>
  <figure class="screen">
    <div class="screen-bar">Due this week<span>5 assets</span></div>
    <div class="table-scroll"><table>
      <thead><tr><th>Asset</th><th>Location</th><th>Task</th><th>Due</th></tr></thead>
      <tbody>{"".join(f'<tr><td><small>{tag}</small>{item}</td><td>{where}</td><td>{task}</td><td><span class="status {kind}">{due}</span></td></tr>' for tag, item, where, task, kind, due in DUE)}</tbody>
    </table></div>
  </figure>
  <p class="screen-note">The same list is on the mobile app, which keeps working without a signal.</p>
</div></section>

<section class="band white"><div class="wrap">
  <div class="intro"><h2>What teams keep in {NAME}</h2></div>
  <div class="kinds">
    <div><h3>Production equipment</h3><p>Presses, compressors, conveyors and the parts that keep them running.</p></div>
    <div><h3>Vehicles</h3><p>Trucks, vans, forklifts and trailers, with mileage and inspections.</p></div>
    <div><h3>Tools and test gear</h3><p>Who has what, and when it needs calibrating.</p></div>
    <div><h3>IT hardware</h3><p>Laptops, phones and network gear, with warranty dates.</p></div>
    <div><h3>Buildings</h3><p>Fire safety, HVAC and the checks inspectors ask about.</p></div>
  </div>
</div></section>

{CTA}"""

PRODUCT = inner("One record for every asset", f"{NAME} replaces the spreadsheets, whiteboards and paper logs teams use to keep track of equipment and its upkeep.", rows([
    ("Labels and scanning", "<p>Print durable QR labels in any size, or register the barcodes and serial numbers your equipment already has. Scanning a label with a phone opens its record, no app needed.</p>"),
    ("Check-in and check-out", "<p>Hand tools and equipment to people, crews or jobs, with due-back dates. See who has an item now and everyone who has had it before.</p>"),
    ("Maintenance schedules", "<p>Set schedules by calendar date, hours of use, mileage or meter readings. Schedules start from the last completed job, so a late service doesn't throw off the next one.</p>"),
    ("Work orders", "<p>Turn a due date or a reported fault into a work order, assign it to a crew, and attach the manual, photos and parts list. Crews close it from their phone.</p>"),
    ("Inspections", "<p>Build checklists for daily vehicle checks, safety walks and equipment sign-offs. A failed item opens a work order on its own.</p>"),
    ("Reports", "<ul><li>Maintenance completed on time, by site and by crew</li><li>Assets due for replacement</li><li>Cost of upkeep per asset</li><li>Full history for audits and insurers</li></ul>"),
    ("Mobile app", "<p>The iPhone and Android app works without a signal. Changes made offline sync as soon as the phone reconnects.</p>"),
    ("Connections", "<p>Import and export spreadsheets, sign in with your company's single sign-on on the Business plan, and use the API to connect your other systems.</p>"),
])) + "\n" + CTA

PRICING_PLANS = [
    ("Starter", "For a single site getting off spreadsheets.", "$79", "/month",
     ["Up to 250 assets", "5 users", "Labels and scanning", "Maintenance schedules", "Email support"], "Book a demo", ""),
    ("Team", "For several sites and crews.", "$249", "/month",
     ["Up to 2,000 assets", "25 users", "Everything in Starter", "Work orders and inspections", "Reports", "Phone support"], "Book a demo", " main"),
    ("Business", "For larger fleets and stricter requirements.", "Custom", "",
     ["Unlimited assets", "Unlimited users", "Everything in Team", "Single sign-on", "API access", "A named account manager"], "Talk to sales", ""),
]

FAQ = [
    ("What counts as an asset?", "Anything you give its own record: a machine, a vehicle, a tool kit, a laptop. Spare parts and consumables are tracked as stock and don't count."),
    ("Can we import what we already have?", "Yes. Upload a spreadsheet and match its columns to fields in a few clicks. We'll help with the first import on any plan."),
    ("Do labels cost extra?", "No. You can print as many labels as you like from the app on any printer. Weatherproof labels are available at cost."),
    ("How does billing work?", "Pay yearly at the prices shown, by card or invoice. Monthly billing is available at a sixth more."),
    ("Can we cancel?", "Yes, at any time. You can export all your records and their history before you go."),
]


def pricing_main() -> str:
    plans = "".join(
        f'<div class="plan{extra}"><h2>{name}</h2><p class="for">{who}</p>'
        f'<p class="price">{price}<small>{per}</small></p>'
        f'<ul>{"".join(f"<li>{item}</li>" for item in items)}</ul>'
        f'<a class="btn{"" if extra else " quiet"}" href="/contact">{action}</a></div>'
        for name, who, price, per, items, action, extra in PRICING_PLANS)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    return inner("Pricing", "Every plan includes the mobile app, unlimited labels and help getting set up. Prices shown are per month, billed yearly.",
                 f'<div class="plans">{plans}</div><p class="note">Need more assets on Starter or Team? Add them in blocks of 250 for $20 a month.</p>'
                 f'<div class="faq"><h2>Questions</h2>{faq}</div>')


SECURITY = inner("Security", f"Your equipment records are part of how your business runs. Here is how {NAME} looks after them.", rows([
    ("Where your data lives", "<p>Customer data is stored in data centres with round-the-clock security and independent audits. It is encrypted in transit and at rest.</p>"),
    ("Signing in", "<ul><li>Two-step verification for every user, which admins can require</li><li>Single sign-on with your identity provider on the Business plan</li><li>Sessions end after a period without use</li></ul>"),
    ("Who sees what", "<p>Admins decide what each person can see and change, down to individual sites. Every change to a record is kept in its history with a name and a time.</p>"),
    ("Backups", "<p>Backups run every night and are kept for 30 days. We test restoring them every month.</p>"),
    ("Our team", "<p>Staff access to customer data is limited to the people who need it to help you, and is logged. Everyone completes security training when they join and every year after.</p>"),
    ("Reporting a problem", "<p>If you think you've found a security issue in our service, please call our support line on <a class=\"nowrap\" href=\"tel:+18005550187\">1-800-555-0187</a> and ask for the security team. Customers can also open a ticket from their account.</p>"),
]))

HELP_ARTICLES = [
    ("signing-in", "Signing in", "<p>Sign in with the email address your company's admin invited, and the password you chose when you accepted the invitation.</p><ol><li>Go to the <a href=\"/signin\">sign-in page</a>.</li><li>Enter your work email and password.</li><li>If your company uses two-step verification, enter the code from your authenticator app.</li></ol><p>If your company signs in through single sign-on, use the link your admin gave you instead.</p>"),
    ("reset-password", "Resetting your password", "<p>Passwords can be reset by your company's admin. Ask them to send you a reset link from the Users page, then follow the link within 24 hours to choose a new password.</p><p>For your security, our support team can't reset a password or tell you which email address an account uses.</p>"),
    ("two-step", "Two-step verification", "<p>Two-step verification asks for a code from an authenticator app each time you sign in on a new device.</p><ol><li>Open your profile and choose Security.</li><li>Scan the code with your authenticator app.</li><li>Enter the six-digit code it shows to finish.</li></ol><p>Lost your phone? Your admin can turn two-step verification off for your account so you can set it up again.</p>"),
    ("import", "Importing assets from a spreadsheet", "<ol><li>Save your spreadsheet as a CSV file with one asset per row.</li><li>Open Assets, choose Import, and pick the file.</li><li>Match each column to a field. Columns you skip are left out.</li><li>Check the preview and choose Import.</li></ol><p>Imports never overwrite existing records unless you tick Update matching assets.</p>"),
    ("labels", "Printing labels", "<p>Open Assets, select the assets you want labels for, and choose Print labels. Pick a label size to match your sheets or label printer. Each label shows the asset number, its name and a code any phone can scan.</p>"),
    ("offline", "Using the mobile app offline", "<p>The app keeps a copy of the assets and work orders for your sites. Changes you make without a signal are saved on the phone and sent as soon as it reconnects. A banner at the top shows how many changes are waiting.</p>"),
]


def help_main() -> str:
    toc = "".join(f'<li><a href="#{key}">{title}</a></li>' for key, title, _ in HELP_ARTICLES)
    articles = "".join(f'<article class="article" id="{key}"><h2>{title}</h2>{body}</article>'
                       for key, title, body in HELP_ARTICLES)
    return inner("Help center", 'Answers to the questions customers ask us most. Still stuck? Call support on <span class="nowrap">1-800-555-0187</span>.',
                 f'<div class="help"><nav aria-label="Articles"><ul>{toc}</ul></nav><div>{articles}</div></div>')


ABOUT = inner(f"About {NAME}", "We make software for the people who keep equipment running.", f"""<div class="prose">
<p>{NAME} started with a simple problem: a maintenance team that knew every machine in its plant, but kept the record of each one in a different spreadsheet, notebook or head. When someone left, the history went with them.</p>
<p>We built a single place for that knowledge, made it quick enough to use with gloves on, and kept it affordable for teams that don't have an IT department. Today it's used by manufacturers, distributors, schools, contractors and facilities teams to look after their equipment.</p>
<h2>How we work</h2>
<ul><li>We build for the person holding the phone in the yard, not just the manager reading the report.</li><li>We answer the phone. Support is run by people who have used the product every day.</li><li>Your records are yours. You can export everything at any time, in formats any spreadsheet can open.</li></ul>
<h2>Where we are</h2>
<p>We're a small team working remotely across several time zones, which means someone is usually around when your crews start their day.</p>
<p><a class="btn" href="/contact">Get in touch</a></p>
</div>""")

CONTACT = inner("Contact us", "Talk to a person. We answer the phone on weekdays from 8 am to 6 pm Eastern.", """<div class="lines">
<div><h2>Sales</h2><a class="phone" href="tel:+18005550142">1-800-555-0142</a><p>For demos, pricing and questions about whether we're a good fit.</p></div>
<div><h2>Support</h2><a class="phone" href="tel:+18005550187">1-800-555-0187</a><p>Customers can also open a ticket from their account. Most tickets get a reply within a few hours.</p></div>
<div><h2>Billing</h2><a class="phone" href="tel:+18005550163">1-800-555-0163</a><p>For invoices, receipts and changes to your plan.</p></div>
</div>""")

PRIVACY = inner("Privacy policy", f"How {NAME} handles personal information.", f"""<div class="prose">
<p class="updated">Last updated January 2, {YEAR}.</p>
<p>This policy explains what personal information {NAME} collects through its website and service, why, and the choices you have.</p>
<h2>What we collect</h2>
<ul><li>Account details your company gives us, such as users' names, work email addresses and roles.</li><li>Records your team adds to the service, such as assets, locations and maintenance history.</li><li>Technical information, such as IP addresses, browser type and sign-in times, used to keep the service secure and working.</li></ul>
<h2>How we use it</h2>
<p>We use this information to provide and support the service, keep it secure, bill for it, and tell customers about changes to it. We don't sell personal information, and we don't use customer records for advertising.</p>
<h2>Who we share it with</h2>
<p>We share information only with companies that help us run the service, such as hosting and payment providers, under contracts that require them to protect it, or when the law requires it.</p>
<h2>How long we keep it</h2>
<p>We keep customer records for as long as the account is open, and delete them within 90 days of the account closing, unless the law requires us to keep them longer.</p>
<h2>Your choices</h2>
<p>You can ask to see, correct or delete personal information we hold about you. If your account belongs to your employer, please contact your company's admin first. You can also <a href="/contact">contact us</a>.</p>
</div>""")

TERMS = inner("Terms of service", f"The agreement between {NAME} and the customers who use its service.", f"""<div class="prose">
<p class="updated">Last updated January 2, {YEAR}.</p>
<h2>Using the service</h2>
<p>Your company's subscription lets the users it invites use the service for its internal business. Admins are responsible for who they invite and for keeping sign-in details private.</p>
<h2>Your data</h2>
<p>You own the records you put into the service. We process them only to provide the service to you, as described in our <a href="/privacy">privacy policy</a>.</p>
<h2>Payment</h2>
<p>Subscriptions are billed in advance for each month or year. Prices may change at renewal, and we'll tell you at least 30 days before they do.</p>
<h2>Availability</h2>
<p>We work to keep the service available at all times, apart from scheduled maintenance, which we announce in advance.</p>
<h2>Ending the agreement</h2>
<p>You can cancel at any time and export your records before you go. We may suspend accounts that are used to break the law or harm others.</p>
<h2>Liability</h2>
<p>To the extent the law allows, our total liability under these terms is limited to the fees you paid in the twelve months before a claim.</p>
</div>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg bad" role="alert"{hidden}>That email and password don\'t match an account. Check them and try again.</p>'
    return (head(f"Sign in | {NAME}", f"Sign in to your {NAME} account.") + f"""<body>
<main id="main" class="signin">
  <div class="signin-box">
    <a class="brand" href="/">{MARK}<span>{NAME}</span></a>
    <form method="post" action="/signin" data-demo>
      <h1>Sign in</h1>
      {message.format(hidden="" if failed else " hidden")}
      <label for="email">Work email</label>
      <input id="email" name="email" type="email" autocomplete="username" required>
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <label class="check"><input type="checkbox" name="remember"> Keep me signed in</label>
      <button class="btn" type="submit">Sign in</button>
    </form>
    <div class="signin-links">
      <p><a href="/help#reset-password">Forgot your password?</a></p>
      <p>New here? Your company's admin can invite you.</p>
    </div>
  </div>
</main>
<footer class="mini-foot">&copy; {YEAR} {NAME} &nbsp; <a href="/privacy">Privacy</a> &nbsp; <a href="/terms">Terms</a> &nbsp; <a href="/help">Help</a></footer>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", """<section class="oops"><div class="wrap">
<h1>We couldn't find that page</h1>
<p>The address may be mistyped, or the page may have moved. Try the <a href="/">home page</a> or the <a href="/help">help center</a>.</p>
</div></section>""")

UNAVAILABLE = (head(f"Down for maintenance | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back in a few minutes</h1>
<p>{NAME} is down for scheduled maintenance. Your data is safe, and the service will be back shortly. Please try again in a few minutes.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None),
    ("/product", "product.html", "Features"),
    ("/pricing", "pricing.html", "Pricing"),
    ("/security", "security.html", "Security"),
    ("/help", "help.html", "Help center"),
    ("/about", "about.html", "About"),
    ("/contact", "contact.html", "Contact us"),
    ("/privacy", "privacy.html", "Privacy policy"),
    ("/terms", "terms.html", "Terms of service"),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="software-company",
        name="Software company",
        description="A small software company (asset tracking and maintenance), with a customer sign-in. Takes the site's name.",
        named=True,
    )
    mains = {
        "/": HOME,
        "/product": PRODUCT,
        "/pricing": pricing_main(),
        "/security": SECURITY,
        "/help": help_main(),
        "/about": ABOUT,
        "/contact": CONTACT,
        "/privacy": PRIVACY,
        "/terms": TERMS,
    }
    descriptions = {
        "/": f"{NAME}: asset tracking and maintenance software for operations teams.",
        "/product": f"What {NAME} does: labels, check-out, maintenance schedules, work orders and reports.",
        "/pricing": f"{NAME} plans and prices.",
        "/security": f"How {NAME} protects customer data.",
        "/help": f"Help with signing in, importing assets, labels and the mobile app.",
        "/about": f"About {NAME}.",
        "/contact": f"Phone numbers for {NAME} sales, support and billing.",
        "/privacy": f"{NAME} privacy policy.",
        "/terms": f"{NAME} terms of service.",
    }
    for url, filename, title in PAGES:
        site.page(url, filename, page(title, descriptions[url], url, mains[url]))
    site.page("/signin", "signin.html", signin(failed=False))
    site.login("/signin", "signin-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/help"]

    site.basics([url for url, _, _ in PAGES], FAVICON, private=["/signin"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("barlow-400", "barlow-500", "barlow-semi-condensed-600")
    return site
