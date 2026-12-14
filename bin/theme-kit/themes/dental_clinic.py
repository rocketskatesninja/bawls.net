"""A family dental practice: services, new patients, emergencies, and a
patient portal sign-in for the decoy to record. Takes the site's name
({{site_name}}).

Look: a local practice's site. A berry hero whose lower edge curves like a
smile (the one memorable thing), blush and white below, rounded shapes, and
Atkinson Hyperlegible (OFL, self-hosted), a typeface drawn for legibility. No
forms but sign-in, no people, no addresses, no clinical advice beyond "call
us" and "call your local emergency number", phone numbers in the fictional
555-01xx range."""

NAME = "{{site_name}}"
YEAR = "{{year}}"
PHONE = ("1-888-555-0124", "tel:+18885550124")

NAV = [("Services", "/services"), ("New patients", "/new-patients"), ("Emergencies", "/emergencies"),
       ("About", "/about"), ("Contact", "/contact")]

HOURS = [("Monday", "8 am to 6 pm"), ("Tuesday", "8 am to 6 pm"), ("Wednesday", "8 am to 6 pm"),
         ("Thursday", "8 am to 7 pm"), ("Friday", "8 am to 3 pm"), ("Saturday", "8 am to noon, twice a month"),
         ("Sunday", "Closed")]

MARK = ('<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">'
        '<circle cx="16" cy="16" r="16" fill="#9b2c5e"/>'
        '<path d="M10.5 9.5c2-1.2 3.6-.4 5.5.4 1.9-.8 3.5-1.6 5.5-.4 2.4 1.5 1.6 5.4.6 8.1-.7 1.9-1 5.4-2.6 5.4-1.5 0-1.4-3.8-3.5-3.8s-2 3.8-3.5 3.8c-1.6 0-1.9-3.5-2.6-5.4-1-2.7-1.8-6.6.6-8.1z" fill="#fff"/></svg>')

CSS = """\
@font-face { font-family: "Atkinson Hyperlegible"; src: url(/assets/fonts/atkinson-hyperlegible-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Atkinson Hyperlegible"; src: url(/assets/fonts/atkinson-hyperlegible-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }

:root {
  --white: #fff; --ink: #2b1f27; --muted: #66565f; --rule: #ecdde4; --blush: #fbeef3;
  --berry: #9b2c5e; --berry-deep: #7a2049; --berry-soft: #f3d3e1; --ok: #23704a;
  --font: "Atkinson Hyperlegible", system-ui, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--white); color: var(--ink); font: 400 1.125rem/1.6 var(--font); }
h1, h2, h3 { font-weight: 700; line-height: 1.15; margin: 0 0 .5em; text-wrap: balance; }
h1 { font-size: clamp(2.2rem, 4.4vw, 3.4rem); }
h2 { font-size: clamp(1.6rem, 2.8vw, 2.2rem); }
h3 { font-size: 1.25rem; margin-bottom: .3em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--berry); text-underline-offset: .18em; }
a:hover { color: var(--berry-deep); }
:focus-visible { outline: 3px solid var(--berry); outline-offset: 3px; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--white); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Utility bar */
.utility { background: var(--berry-deep); color: #fff; font-size: .95rem; }
.utility-in { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 24px; padding-top: 8px; padding-bottom: 8px; }
.utility a { color: #fff; }
.utility-links { display: flex; flex-wrap: wrap; gap: 4px 22px; }
@media (max-width: 640px) { .utility .hours-note { display: none; } }

/* Header */
.top { background: var(--white); }
.top-in { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 28px; min-height: 76px; }
.brand { display: flex; align-items: center; gap: 12px; min-width: 0; max-width: 340px; color: var(--ink); text-decoration: none; font-weight: 700; font-size: 1.25rem; line-height: 1.15; }
.brand svg { flex: none; }
.brand span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.links { display: flex; gap: 22px; margin-left: auto; }
.links a { color: var(--ink); text-decoration: none; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: var(--berry); text-decoration: underline; text-decoration-thickness: 2px; }
@media (max-width: 1000px) {
  .top-in { padding-top: 14px; padding-bottom: 14px; }
  .links { order: 3; width: 100%; margin-left: 0; flex-wrap: wrap; gap: 6px 20px; }
  .brand { flex: 1 1 auto; }
}

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 24px;
  border: 2px solid var(--berry); border-radius: 999px; background: var(--berry); color: #fff;
  font: 700 1.05rem/1 var(--font); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--berry-deep); border-color: var(--berry-deep); color: #fff; }
.btn.white { background: #fff; border-color: #fff; color: var(--berry-deep); }
.btn.white:hover { background: var(--blush); border-color: var(--blush); color: var(--berry-deep); }
.btn.ghost { background: transparent; border-color: #fff; color: #fff; }
.btn.ghost:hover { background: rgba(255, 255, 255, .12); color: #fff; }
.btn.sm { min-height: 42px; padding: 0 18px; font-size: 1rem; }

/* Home: the smile */
.hero { position: relative; padding: 64px 0 150px; background: var(--berry); color: #fff;
  border-radius: 0 0 50% 50% / 0 0 120px 120px; text-align: center; }
.hero h1 { max-width: 15em; margin-left: auto; margin-right: auto; }
.hero .lede { max-width: 33em; margin: 0 auto; font-size: 1.25rem; color: #fbe3ee; }
.actions { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-top: 28px; }
.tiles { position: relative; margin-top: -96px; }
.tiles-in { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.tile { padding: 24px 24px 22px; background: var(--white); border-radius: 20px; box-shadow: 0 2px 0 var(--rule), 0 14px 36px -18px rgba(43, 31, 39, .35); }
.tile h2 { font-size: 1.3rem; margin-bottom: .45em; }
.tile p { color: var(--muted); margin-bottom: .6em; }
.tile dl { margin: 0 0 .6em; }
.tile dl div { display: flex; justify-content: space-between; gap: 12px; padding: 3px 0; }
.tile dt { color: var(--muted); }
.tile dd { margin: 0; text-align: right; }
@media (max-width: 880px) {
  .hero { padding: 44px 0 110px; border-radius: 0 0 50% 50% / 0 0 64px 64px; }
  .tiles { margin-top: -64px; }
  .tiles-in { grid-template-columns: minmax(0, 1fr); }
}
.band { padding: 80px 0; }
.band.blush { background: var(--blush); }
.intro { max-width: 36em; margin-bottom: 36px; }
.intro p { color: var(--muted); margin: 0; }
.care { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px 40px; margin: 0; padding: 0; list-style: none; }
.care li { display: grid; grid-template-columns: 44px minmax(0, 1fr); grid-template-rows: auto 1fr; gap: 0 16px; }
.care svg { grid-row: span 2; }
.care p { margin: 0; color: var(--muted); }
@media (max-width: 880px) { .care { grid-template-columns: minmax(0, 1fr); gap: 26px; } }
.visit { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; margin: 0; padding: 0; list-style: none; counter-reset: v; }
.visit li { counter-increment: v; }
.visit li::before { content: counter(v); display: grid; place-items: center; width: 46px; height: 46px; margin-bottom: 14px;
  border-radius: 50%; background: var(--berry); color: #fff; font-weight: 700; font-size: 1.2rem; }
.visit p { margin: 0; color: var(--muted); }
@media (max-width: 880px) { .visit { grid-template-columns: minmax(0, 1fr); gap: 26px; } }

/* Inner pages */
.page-head { padding: 52px 0 76px; background: var(--berry); color: #fff; border-radius: 0 0 50% 50% / 0 0 48px 48px; }
.page-head p { max-width: 36em; color: #fbe3ee; font-size: 1.2rem; margin: 0; }
.body { padding: 56px 0 88px; }
.prose { max-width: 40em; }
.prose h2 { font-size: 1.5rem; margin-top: 1.5em; }
.prose h2:first-child { margin-top: 0; }
.prose ul { padding-left: 1.2em; }
.prose li + li { margin-top: .3em; }
.split { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: 48px; align-items: start; }
.aside { padding: 26px; background: var(--blush); border-radius: 20px; }
.aside h2 { font-size: 1.3rem; }
.aside p:last-child { margin-bottom: 0; }
@media (max-width: 880px) { .split { grid-template-columns: minmax(0, 1fr); } }
.alert { margin: 0 0 32px; padding: 20px 22px; border-radius: 16px; background: #fff4e5; border: 2px solid #e8a33d; }
.alert strong { display: block; margin-bottom: 4px; }
.alert p { margin: 0; }
.services { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
.services section { padding: 26px; border: 2px solid var(--rule); border-radius: 20px; }
.services h2 { font-size: 1.35rem; }
.services p:last-child { margin-bottom: 0; }
@media (max-width: 760px) { .services { grid-template-columns: minmax(0, 1fr); } }
.hours { width: 100%; border-collapse: collapse; }
.hours th, .hours td { padding: 8px 0; text-align: left; border-bottom: 1px solid var(--rule); font-weight: 400; }
.hours td { text-align: right; }

/* Footer */
.foot { background: var(--ink); color: #e3d5dc; padding: 48px 0 32px; font-size: 1rem; }
.foot-in { display: grid; grid-template-columns: minmax(0, 1.4fr) repeat(2, minmax(0, 1fr)); gap: 32px; }
.foot h2 { font-size: 1.05rem; color: #fff; }
.foot ul { list-style: none; margin: 0; padding: 0; }
.foot li + li { margin-top: .4em; }
.foot a { color: #e3d5dc; }
.foot a:hover { color: #fff; }
.foot .brand { color: #fff; }
.foot-about p { margin: 14px 0 0; }
.legal { margin: 36px 0 0; padding-top: 18px; border-top: 1px solid #4a3a44; font-size: .95rem; }
@media (max-width: 760px) { .foot-in { grid-template-columns: minmax(0, 1fr); } }

/* Patient portal */
.portal { min-height: 100vh; background: var(--blush); }
.portal-head { padding: 22px 24px 96px; background: var(--berry); border-radius: 0 0 50% 50% / 0 0 64px 64px; }
.portal-head .brand { color: #fff; max-width: 100%; justify-content: center; }
.portal-head .brand span { white-space: normal; text-align: center; }
.portal-box { width: min(calc(100% - 40px), 420px); margin: -64px auto 40px; padding: 32px 30px; background: var(--white); border-radius: 22px; box-shadow: 0 14px 36px -18px rgba(43, 31, 39, .35); }
.portal-box h1 { font-size: 1.9rem; text-align: center; margin-bottom: .2em; }
.portal-box .sub { text-align: center; color: var(--muted); }
label { display: block; margin: 18px 0 6px; font-weight: 700; }
input[type=email], input[type=password], input[type=text] { width: 100%; min-height: 50px; padding: 0 16px; border: 2px solid #d9c3cd; border-radius: 14px;
  background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--berry); outline: 3px solid var(--berry-soft); }
.portal-box button { width: 100%; margin-top: 26px; }
.form-msg { margin: 16px 0 0; padding: 12px 16px; border-radius: 12px; background: #fde8e8; color: #8a1f1f; }
.portal-help { margin: 22px 0 0; text-align: center; color: var(--muted); font-size: 1rem; }
.portal-foot { padding: 0 20px 40px; text-align: center; color: var(--muted); font-size: 1rem; }

/* Errors */
.oops { padding: 88px 0 120px; }
.oops p { max-width: 34em; color: var(--muted); font-size: 1.15rem; }
"""


def icon(path: str) -> str:
    return (f'<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="22" fill="#fbeef3"/>'
            f'<path d="{path}" stroke="#9b2c5e" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


CARE = [
    ("Checkups and cleaning", "An exam, a cleaning and X-rays when they're due, usually twice a year.",
     "M15 14c3-2 5-.5 7 .5 2-1 4-2.5 7-.5 3 2 1 8 0 11-1 2.5-1.5 6-3.5 6s-2-4.5-3.5-4.5S20 31 18 31s-2.5-3.5-3.5-6c-1-3-3-9 .5-11z"),
    ("Fillings and repairs", "Tooth-coloured fillings, crowns and bridges, usually done in one or two visits.",
     "M14 30l9-16 7 7-16 9zM25 12l7 7"),
    ("Children's dentistry", "Gentle first visits from age one, sealants, and advice for parents.",
     "M22 13a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM14 32c1.5-5 4.5-7.5 8-7.5s6.5 2.5 8 7.5"),
    ("Gum care", "Deep cleaning and regular care for gums that bleed or have pulled back.",
     "M12 22c4 4 16 4 20 0M14 18h16"),
    ("Whitening", "In-office whitening, or custom trays to use at home.",
     "M22 11v4M22 29v4M11 22h4M29 22h4M14.5 14.5l2.8 2.8M26.7 26.7l2.8 2.8M14.5 29.5l2.8-2.8M26.7 17.3l2.8-2.8"),
    ("Emergency appointments", "Same-day appointments for pain, swelling, and broken or knocked-out teeth.",
     "M22 12v12M22 29v2"),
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
<div class="utility"><div class="wrap utility-in">
  <span class="hours-note">Open weekdays from 8 am, and two Saturday mornings a month</span>
  <span class="utility-links"><a href="{PHONE[1]}">{PHONE[0]}</a><a href="/patient-portal">Patient portal</a></span>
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
        <p>Family and general dentistry. Call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a> to book.</p></div>
      <div><h2>Patients</h2><ul><li><a href="/new-patients">New patients</a></li><li><a href="/emergencies">Emergencies</a></li><li><a href="/patient-portal">Patient portal</a></li></ul></div>
      <div><h2>Practice</h2><ul><li><a href="/services">Services</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact and hours</a></li><li><a href="/privacy">Privacy notice</a></li></ul></div>
    </div>
    <p class="legal">&copy; {YEAR} {NAME}. In a medical emergency, call your local emergency number.</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Family and general dentistry" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def inner(heading: str, lede: str, body: str) -> str:
    return (f'<section class="page-head"><div class="wrap"><h1>{heading}</h1><p>{lede}</p></div></section>\n'
            f'<section class="body"><div class="wrap">{body}</div></section>')


HOURS_TABLE = '<table class="hours"><tbody>' + "".join(f"<tr><th>{d}</th><td>{h}</td></tr>" for d, h in HOURS) + "</tbody></table>"

HOME = f"""<section class="hero"><div class="wrap">
  <h1>Friendly dental care for the whole family</h1>
  <p class="lede">{NAME} looks after the teeth of children, parents and grandparents: checkups, fillings, crowns, and same-day help when something hurts.</p>
  <div class="actions"><a class="btn white" href="{PHONE[1]}">Call to book</a><a class="btn ghost" href="/new-patients">New patients</a></div>
</div></section>
<section class="tiles"><div class="wrap tiles-in">
  <div class="tile"><h2>Opening hours</h2><dl>
    <div><dt>Mon to Wed</dt><dd>8 am to 6 pm</dd></div><div><dt>Thursday</dt><dd>8 am to 7 pm</dd></div>
    <div><dt>Friday</dt><dd>8 am to 3 pm</dd></div><div><dt>Saturday</dt><dd>Twice a month</dd></div></dl>
    <a href="/contact">All hours and contact details</a></div>
  <div class="tile"><h2>New patients</h2><p>We're welcoming new patients of every age. Your first visit takes about an hour.</p><a href="/new-patients">What to expect</a></div>
  <div class="tile"><h2>In pain?</h2><p>Call us first thing. We keep time free every day for patients who need to be seen today.</p><a href="/emergencies">Dental emergencies</a></div>
</div></section>
<section class="band"><div class="wrap">
  <div class="intro"><h2>How we can help</h2><p>Everyday dentistry for every age, in one practice, with time to explain what we're doing.</p></div>
  <ul class="care">{"".join(f"<li>{icon(d)}<h3>{t}</h3><p>{p}</p></li>" for t, p, d in CARE)}</ul>
</div></section>
<section class="band blush"><div class="wrap">
  <div class="intro"><h2>Your first visit</h2><p>Nervous about the dentist? Tell us when you call. We'll go at your pace.</p></div>
  <ol class="visit">
    <li><h3>Call to book</h3><p>We'll find a time, check your insurance, and send your forms through the patient portal.</p></li>
    <li><h3>Get to know us</h3><p>A full exam, X-rays if you need them, and a cleaning if there's time.</p></li>
    <li><h3>Make a plan together</h3><p>We'll explain what we found, what it costs, and what can wait.</p></li>
  </ol>
</div></section>"""

SERVICES = inner("Services", "Everyday dentistry for children and adults, in one practice.", """<div class="services">
  <section><h2>Checkups and cleaning</h2><p>A check of your teeth, gums and mouth, a cleaning by a hygienist, and X-rays when they're due. Most patients come twice a year.</p></section>
  <section><h2>Fillings</h2><p>Tooth-coloured fillings that match your teeth. Most take less than an hour.</p></section>
  <section><h2>Crowns and bridges</h2><p>Crowns to protect a weakened tooth, and bridges to replace a missing one, made to match your smile.</p></section>
  <section><h2>Root canal treatment</h2><p>Treatment to save a tooth that is infected or badly damaged, usually over one or two visits.</p></section>
  <section><h2>Children's dentistry</h2><p>Gentle first visits from age one, sealants to protect back teeth, and practical advice for parents.</p></section>
  <section><h2>Gum care</h2><p>Deep cleaning and regular care for gums that bleed, are swollen, or have pulled back from the teeth.</p></section>
  <section><h2>Extractions</h2><p>Removing teeth that can't be saved, including most wisdom teeth. We refer complex cases to a specialist.</p></section>
  <section><h2>Whitening</h2><p>Whitening in the office in a single visit, or custom trays to use at home.</p></section>
</div>""")

NEW_PATIENTS = inner("New patients", "Welcome. Here's what to expect, what to bring, and how payment works.", f"""<div class="split">
  <div class="prose">
    <h2>Booking</h2>
    <p>Call us on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>. We'll find a time, check your insurance, and send your health history forms through the patient portal so you can fill them in at home.</p>
    <h2>Your first visit</h2>
    <p>Allow about an hour. The dentist will look at your teeth, gums and mouth, take X-rays if you need them, and talk you through what they found. If there's time, a hygienist will clean your teeth the same day.</p>
    <h2>What to bring</h2>
    <ul><li>Your insurance card and photo ID</li><li>A list of the medicines you take</li><li>Your previous dentist's details, if you'd like us to ask for your records and X-rays</li></ul>
    <h2>Children</h2>
    <p>We like to see children by their first birthday. A parent stays with them throughout, and the first visits are short and fun.</p>
  </div>
  <div class="aside">
    <h2>Insurance and payment</h2>
    <p>We accept most dental insurance plans and send the claim for you. If you don't have insurance, ask about our yearly membership plan, which covers checkups and cleanings for a fixed monthly fee.</p>
    <p>Before any treatment beyond a checkup, we'll give you a written estimate of what you'll pay.</p>
  </div>
</div>""")

EMERGENCIES = inner("Dental emergencies", "Toothache, swelling, a broken tooth or a knocked-out tooth: call us straight away.", f"""
<div class="alert" role="note"><strong>Call your local emergency number</strong><p>if you have swelling that affects your breathing or swallowing, heavy bleeding that won't stop, or a serious injury to your face or jaw.</p></div>
<div class="split">
  <div class="prose">
    <h2>During opening hours</h2>
    <p>Call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a> as early in the day as you can. We keep appointments free every day for patients who need to be seen today, including people who aren't yet our patients.</p>
    <h2>Evenings and weekends</h2>
    <p>Call the same number. The recorded message gives the number of the dentist on call, who will advise you and arrange to see you if it can't wait.</p>
    <h2>When to call us</h2>
    <ul><li>Toothache that keeps you awake or doesn't settle with ordinary pain relief</li><li>Swelling in your gum or face</li><li>A broken, loose or knocked-out tooth</li><li>A lost filling or crown that is sharp or painful</li></ul>
  </div>
  <div class="aside"><h2>Opening hours</h2>{HOURS_TABLE}</div>
</div>""")

ABOUT = inner(f"About {NAME}", "A family practice where the same dentist sees you year after year.", f"""<div class="prose">
<p>{NAME} is a general dental practice caring for families of every age. Our team of dentists, hygienists and assistants has looked after many of our patients since they were children.</p>
<h2>How we work</h2>
<p>We take time to explain what we see and what we recommend, and we always tell you the cost before we start. If something can safely wait, we'll say so.</p>
<p>For treatment we don't provide, such as braces or complex surgery, we refer you to a trusted specialist and stay in touch with them about your care.</p>
<h2>Nervous patients</h2>
<p>Many of our patients were anxious about the dentist when they first came to us. Tell us when you book. We'll give you longer appointments, explain each step before we do it, and stop whenever you raise your hand.</p>
<h2>Accessibility</h2>
<p>The practice is on the ground floor with step-free access, and every treatment room has space for a wheelchair.</p>
</div>""")

CONTACT = inner("Contact and hours", "Call to book, change or cancel an appointment. Please give us a day's notice if you can't make it.", f"""<div class="split">
  <div class="prose">
    <h2>Phone</h2>
    <p><a href="{PHONE[1]}">{PHONE[0]}</a> for appointments, questions and emergencies. Outside opening hours the message gives the on-call dentist's number.</p>
    <h2>Billing and insurance</h2>
    <p><a href="tel:+18885550125">1-888-555-0125</a>, weekdays 9 am to 4 pm.</p>
    <h2>Patient portal</h2>
    <p>Fill in forms, see your appointments, pay a bill, and message the front desk through the <a href="/patient-portal">patient portal</a>.</p>
  </div>
  <div class="aside"><h2>Opening hours</h2>{HOURS_TABLE}</div>
</div>""")

PRIVACY = inner("Notice of privacy practices", f"How {NAME} uses and protects your health information.", f"""<div class="prose">
<p>This notice describes how your health information may be used and disclosed, and how you can get access to it. Please read it carefully.</p>
<h2>How we use your information</h2>
<p>We use your health information to treat you, to bill you or your insurer for that treatment, and to run the practice, for example to check the quality of our care. We share it with other healthcare providers involved in your care, such as a specialist we refer you to.</p>
<h2>When we need your permission</h2>
<p>We will not use or share your information for marketing, or sell it. Other uses not described in this notice require your written permission, which you can withdraw at any time.</p>
<h2>Your rights</h2>
<ul><li>See and get a copy of your records</li><li>Ask us to correct them</li><li>Ask us to limit what we use or share</li><li>Get a list of those we've shared your information with</li><li>Choose how we contact you</li></ul>
<h2>This website</h2>
<p>This website keeps standard server logs (the address your request came from, the page and the time) for security, for 30 days. It does not hold your health records; the patient portal does, behind your sign-in.</p>
<h2>Questions</h2>
<p>Call the practice on <span class="nowrap">{PHONE[0]}</span> and ask for the privacy officer.</p>
<p>Effective January {YEAR}.</p>
</div>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>We couldn\'t sign you in. Check your email and password, or call the front desk.</p>'
    return (head(f"Patient portal | {NAME}", f"Sign in to the {NAME} patient portal.") + f"""<body class="portal">
<div class="portal-head"><a class="brand" href="/">{MARK}<span>{NAME}</span></a></div>
<main id="main">
  <form class="portal-box" method="post" action="/patient-portal" data-demo>
    <h1>Patient portal</h1>
    <p class="sub">Forms, appointments, bills and messages.</p>
    {message.format(hidden="" if failed else " hidden")}
    <label for="email">Email</label>
    <input id="email" name="email" type="email" autocomplete="username" required>
    <label for="password">Password</label>
    <input id="password" name="password" type="password" autocomplete="current-password" required>
    <button class="btn" type="submit">Sign in</button>
    <p class="portal-help">No account yet? We'll send you an invitation when you book. Forgotten your password? Call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
  </form>
</main>
<p class="portal-foot">In pain? Don't wait for a message: call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", f"""<section class="oops"><div class="wrap">
<h1>Page not found</h1>
<p>We can't find that page. Try the <a href="/">home page</a>, or call us on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
</div></section>""")

UNAVAILABLE = (head(f"Back shortly | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back shortly</h1>
<p>Our website is being updated. The practice is open as usual: call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None, HOME, f"{NAME}: family and general dentistry. Checkups, fillings, crowns, children's dentistry and same-day emergencies."),
    ("/services", "services.html", "Services", SERVICES, f"Dental services at {NAME}."),
    ("/new-patients", "new-patients.html", "New patients", NEW_PATIENTS, f"Booking your first visit at {NAME}, what to bring, insurance and payment."),
    ("/emergencies", "emergencies.html", "Dental emergencies", EMERGENCIES, f"What to do in a dental emergency, in and out of hours."),
    ("/about", "about.html", "About", ABOUT, f"About {NAME}."),
    ("/contact", "contact.html", "Contact and hours", CONTACT, f"Phone numbers and opening hours for {NAME}."),
    ("/privacy", "privacy.html", "Notice of privacy practices", PRIVACY, f"How {NAME} uses and protects your health information."),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="dental-clinic",
        name="Dental clinic",
        description="A family dental practice, with a patient portal sign-in. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/patient-portal", "patient-portal.html", signin(failed=False))
    site.login("/patient-portal", "patient-portal-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/new-patients"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/patient-portal"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("atkinson-hyperlegible-400", "atkinson-hyperlegible-700")
    return site
