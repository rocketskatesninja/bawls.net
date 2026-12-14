"""A small general-practice law firm for businesses and families: practice
areas, the lawyers (described by team, no named people), fees, and a client
portal sign-in for the decoy to record. Takes the site's name ({{site_name}}).

Look: a letterhead. White paper, ink, oxblood, the firm's name centred in Libre
Caslon Text (OFL, self-hosted) over a hairline rule; text-led pages in a
narrow reading column. No forms but sign-in, no people, no addresses, phone
numbers in the fictional 555-01xx range, and the usual "not legal advice"
notice."""

NAME = "{{site_name}}"
YEAR = "{{year}}"
PHONE = ("1-888-555-0186", "tel:+18885550186")

NAV = [("Practice areas", "/practice-areas"), ("Our lawyers", "/lawyers"), ("Fees", "/fees"), ("Contact", "/contact")]

LOCK = ('<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="6" width="10" height="7" rx="1.5" fill="currentColor"/>'
        '<path d="M4.5 6V4.5a2.5 2.5 0 0 1 5 0V6" stroke="currentColor" stroke-width="1.6" fill="none"/></svg>')

CSS = """\
@font-face { font-family: "Libre Caslon Text"; src: url(/assets/fonts/libre-caslon-text-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Libre Caslon Text"; src: url(/assets/fonts/libre-caslon-text-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }

:root {
  --paper: #fff; --ink: #1d1b20; --muted: #5f5a62; --rule: #e2dde0; --tint: #f7f2f3;
  --ox: #7a2330; --ox-deep: #5c1823;
  --serif: "Libre Caslon Text", Georgia, "Times New Roman", serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.0625rem/1.75 var(--serif); }
h1, h2, h3 { font-weight: 400; line-height: 1.2; margin: 0 0 .55em; text-wrap: balance; }
h1 { font-size: clamp(2rem, 3.8vw, 3rem); }
h2 { font-size: clamp(1.5rem, 2.4vw, 1.9rem); }
h3 { font-size: 1.2rem; font-weight: 700; margin-bottom: .3em; }
p { margin: 0 0 1.1em; text-wrap: pretty; }
a { color: var(--ox); text-underline-offset: .2em; text-decoration-thickness: 1px; }
a:hover { color: var(--ox-deep); text-decoration-thickness: 2px; }
:focus-visible { outline: 2px solid var(--ox); outline-offset: 3px; }
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--paper); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Letterhead */
.letterhead { border-top: 5px solid var(--ox); text-align: center; }
.firm { display: block; padding: 34px 0 6px; color: var(--ink); text-decoration: none; font-size: clamp(1.7rem, 3.4vw, 2.5rem); line-height: 1.15; letter-spacing: .01em; text-wrap: balance; overflow-wrap: anywhere; }
.firm:hover { color: var(--ink); }
.firm-line { margin: 0 0 22px; color: var(--muted); font-size: 1rem; }
.letterhead nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 30px; padding: 14px 0; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); }
.letterhead nav a { color: var(--ink); text-decoration: none; white-space: nowrap; }
.letterhead nav a:hover, .letterhead nav a[aria-current="page"] { color: var(--ox); text-decoration: underline; }
.letterhead nav .portal-link { display: inline-flex; align-items: center; gap: 6px; color: var(--ox); }
@media (max-width: 600px) { .firm { padding-top: 26px; } .letterhead nav { gap: 4px 20px; justify-content: flex-start; padding-left: 24px; padding-right: 24px; } }

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 46px; padding: 0 22px;
  border: 1px solid var(--ox); border-radius: 2px; background: var(--ox); color: #fff;
  font: 400 1rem/1 var(--serif); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--ox-deep); border-color: var(--ox-deep); color: #fff; }
.btn.plain { background: transparent; color: var(--ox); }
.btn.plain:hover { background: var(--tint); color: var(--ox-deep); }

/* Home */
.opening { padding: 64px 0 72px; }
.opening-in { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 72px; align-items: start; }
.opening .lede { font-size: 1.2rem; color: var(--muted); max-width: 30em; }
.call { display: flex; flex-wrap: wrap; align-items: center; gap: 14px 22px; margin-top: 30px; }
.call .tel { font-size: 1.35rem; color: var(--ink); text-decoration: none; }
.first { margin: 0; padding: 28px 30px 10px; background: var(--tint); border-top: 3px solid var(--ox); }
.first h2 { font-size: 1.3rem; margin-bottom: .9em; }
.first ol { margin: 0; padding: 0; list-style: none; counter-reset: s; }
.first li { position: relative; padding: 0 0 20px 44px; counter-increment: s; }
.first li::before { content: counter(s); position: absolute; left: 0; top: -1px; width: 28px; height: 28px; display: grid; place-items: center;
  border: 1px solid var(--ox); border-radius: 50%; color: var(--ox); font-size: .95rem; line-height: 1; }
.first strong { display: block; font-weight: 700; }
.first span { color: var(--muted); }
@media (max-width: 860px) { .opening { padding: 44px 0 56px; } .opening-in { grid-template-columns: minmax(0, 1fr); gap: 44px; } }
.areas-band { padding: 64px 0; border-top: 1px solid var(--rule); }
.areas-band > .wrap > h2 { text-align: center; margin-bottom: 1.2em; }
.areas { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 64px; margin: 0; padding: 0; list-style: none; }
.areas li { padding: 20px 0; border-top: 1px solid var(--rule); }
.areas a { font-size: 1.3rem; text-decoration: none; }
.areas a:hover { text-decoration: underline; }
.areas p { margin: 4px 0 0; color: var(--muted); }
@media (max-width: 760px) { .areas { grid-template-columns: minmax(0, 1fr); } }
.charge { padding: 64px 0 72px; background: var(--tint); }
.charge-in { max-width: 44em; margin: 0 auto; text-align: center; }
.charge p { color: var(--muted); font-size: 1.1rem; }

/* Inner pages: a reading column */
.leaf { padding: 56px 0 88px; }
.leaf-in { max-width: 44em; margin: 0 auto; }
.leaf-in > h1 { text-align: center; }
.leaf-in > .standfirst { text-align: center; color: var(--muted); font-size: 1.15rem; margin-bottom: 2.4em; padding-bottom: 1.6em; border-bottom: 1px solid var(--rule); }
.leaf h2 { margin-top: 1.6em; }
.leaf ul { padding-left: 1.2em; }
.leaf li + li { margin-top: .3em; }
.contents { display: flex; flex-wrap: wrap; gap: 6px 22px; margin: 0 0 2em; padding: 0; list-style: none; justify-content: center; }
.area { padding-top: 1.4em; margin-top: 1.4em; border-top: 1px solid var(--rule); }
.area h2 { margin-top: 0; }
table.fees { width: 100%; border-collapse: collapse; margin: 0 0 1.5em; }
.fees th, .fees td { text-align: left; padding: 12px 0; border-bottom: 1px solid var(--rule); vertical-align: top; }
.fees th { font-weight: 400; color: var(--muted); font-size: .95rem; }
.fees td:last-child, .fees th:last-child { text-align: right; padding-left: 20px; white-space: nowrap; }
.lines { margin: 0; }
.lines div { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 4px 24px; padding: 16px 0; border-bottom: 1px solid var(--rule); }
.lines dt { font-weight: 700; }
.lines dd { margin: 0; text-align: right; }
.lines .note { grid-column: 1 / -1; color: var(--muted); text-align: left; }
@media (max-width: 520px) { .lines div { grid-template-columns: minmax(0, 1fr); } .lines dd { text-align: left; } }

/* Footer */
.foot { border-top: 1px solid var(--rule); padding: 40px 0 36px; font-size: .95rem; color: var(--muted); }
.foot-in { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 18px 40px; }
.foot nav { display: flex; flex-wrap: wrap; gap: 6px 22px; }
.foot a { color: var(--muted); }
.notice { margin: 24px 0 0; max-width: 62em; font-size: .9rem; }

/* Client portal sign-in */
.portal-page { min-height: 100vh; display: flex; flex-direction: column; background: var(--tint); }
.portal-page .letterhead { background: var(--paper); }
.portal-main { flex: 1; display: grid; place-items: center; padding: 48px 20px 64px; }
.portal-box { width: min(100%, 420px); padding: 34px 32px 30px; background: var(--paper); border: 1px solid var(--rule); border-top: 3px solid var(--ox); }
.portal-box h1 { font-size: 1.8rem; text-align: center; margin-bottom: .25em; }
.portal-box .sub { text-align: center; color: var(--muted); margin-bottom: 6px; }
label { display: block; margin: 16px 0 6px; font-size: .95rem; }
input[type=email], input[type=password] { width: 100%; min-height: 46px; padding: 0 12px; border: 1px solid #b9b2b6; border-radius: 2px;
  background: #fff; font: 400 1rem var(--serif); color: var(--ink); }
input:focus { border-color: var(--ox); outline: 2px solid #ead7da; }
.portal-box button { width: 100%; margin-top: 24px; }
.form-msg { margin: 14px 0 0; padding: 12px 14px; background: #f8e6e8; color: var(--ox-deep); border-left: 3px solid var(--ox); }
.portal-help { margin: 22px 0 0; text-align: center; color: var(--muted); font-size: .95rem; }

/* Errors */
.oops { padding: 88px 0 120px; text-align: center; }
.oops p { max-width: 34em; margin: 0 auto; color: var(--muted); font-size: 1.1rem; }
"""

AREAS = [
    ("business", "Business law", "Forming companies, contracts, buying and selling a business.",
     "<p>We act for owner-managed businesses from the day they are formed. Most clients come to us for one piece of work and stay because it is easier to call a lawyer who already knows the business.</p>"
     "<ul><li>Choosing a structure and forming the company</li><li>Operating and shareholder agreements</li><li>Customer and supplier contracts</li><li>Buying or selling a business</li><li>Bringing in partners or investors</li></ul>"),
    ("real-estate", "Real estate", "Purchases, sales, commercial leases and landlord matters.",
     "<p>We handle residential and commercial transactions from contract to closing, and act for landlords and tenants on leases.</p>"
     "<ul><li>Residential purchases and sales</li><li>Commercial purchases and financing</li><li>Drafting and reviewing commercial leases</li><li>Landlord and tenant disputes</li></ul>"),
    ("estates", "Wills, trusts and estates", "Wills, trusts, powers of attorney and probate.",
     "<p>Planning ahead spares your family hard decisions later. We keep plans short and clear, and we review them with you when your circumstances change.</p>"
     "<ul><li>Wills and living trusts</li><li>Financial and healthcare powers of attorney</li><li>Planning for a family business</li><li>Administering an estate after a death</li></ul>"),
    ("employment", "Employment", "Advice for employers: hiring, policies and disputes.",
     "<p>We advise employers, from businesses hiring their first person to those with a few hundred staff.</p>"
     "<ul><li>Offer letters and employment agreements</li><li>Handbooks and workplace policies</li><li>Discipline, dismissals and severance</li><li>Responding to claims and agency charges</li></ul>"),
    ("disputes", "Disputes and litigation", "Settling disagreements, and representing you in court when needed.",
     "<p>Most disputes are best settled early, and we will tell you plainly when we think that is true. When a case has to go to court, the lawyer who advised you at the start stays with it.</p>"
     "<ul><li>Contract and partnership disputes</li><li>Debt recovery</li><li>Property and boundary disputes</li><li>Mediation and arbitration</li></ul>"),
    ("family", "Family", "Prenuptial agreements, separation and divorce.",
     "<p>We help couples and families agree on the arrangements that suit them, and represent clients when agreement isn't possible.</p>"
     "<ul><li>Prenuptial and postnuptial agreements</li><li>Separation and divorce</li><li>Dividing property and a family business</li></ul>"),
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


def letterhead(current: str) -> str:
    here = ' aria-current="page"'
    links = "".join(f'<a href="{url}"{here if url == current else ""}>{label}</a>' for label, url in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="letterhead">
  <div class="wrap">
    <a class="firm" href="/">{NAME}</a>
    <p class="firm-line">Attorneys and counselors at law</p>
  </div>
  <nav aria-label="Main">{links}<a class="portal-link" href="/client-portal">{LOCK}Client portal</a></nav>
</header>
"""


NOTICE = ("The information on this website is general and is not legal advice. Contacting the firm does not create an "
          "attorney-client relationship; please do not send confidential information until we have agreed to act for you. "
          "This website may be considered attorney advertising.")

FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <span>&copy; {YEAR} {NAME}. <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a></span>
      <nav aria-label="Footer"><a href="/practice-areas">Practice areas</a><a href="/lawyers">Our lawyers</a><a href="/fees">Fees</a><a href="/contact">Contact</a><a href="/privacy">Privacy</a></nav>
    </div>
    <p class="notice">{NOTICE}</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the letterhead and footer. No title: the home page."""
    full_title = f"{NAME} | Attorneys for businesses and families" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + letterhead(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def leaf(heading: str, standfirst: str, body: str) -> str:
    return (f'<section class="leaf"><div class="wrap"><div class="leaf-in"><h1>{heading}</h1>'
            f'<p class="standfirst">{standfirst}</p>{body}</div></div></section>')


HOME = f"""<section class="opening"><div class="wrap opening-in">
  <div>
    <h1>Clear legal advice for businesses and families</h1>
    <p class="lede">{NAME} is a general practice firm. We form and advise companies, handle property transactions, prepare wills and trusts, and settle disputes, with a lawyer you can reach directly.</p>
    <div class="call"><a class="btn" href="{PHONE[1]}">Call to book a first meeting</a><a class="tel" href="{PHONE[1]}">{PHONE[0]}</a></div>
  </div>
  <div class="first">
    <h2>When you call us</h2>
    <ol>
      <li><strong>A lawyer calls you back</strong><span>The same business day, to hear what you need and check we can help.</span></li>
      <li><strong>A first meeting at a fixed fee</strong><span>An hour in person or by video, with written notes afterwards.</span></li>
      <li><strong>A written estimate</strong><span>The work, who will do it, and what it will cost, before we start.</span></li>
    </ol>
  </div>
</div></section>
<section class="areas-band"><div class="wrap">
  <h2>Practice areas</h2>
  <ul class="areas">{"".join(f'<li><a href="/practice-areas#{a}">{t}</a><p>{d}</p></li>' for a, t, d, _ in AREAS)}</ul>
</div></section>
<section class="charge"><div class="wrap charge-in">
  <h2>You'll know the cost before we begin</h2>
  <p>Most of our work is done for a fixed fee agreed in advance. Where it can't be, we estimate the hours, tell you if the estimate changes, and bill monthly with a description of every item.</p>
  <a class="btn plain" href="/fees">How our fees work</a>
</div></section>"""

PRACTICE = leaf("Practice areas", "We advise owner-managed businesses and the families behind them. These are the areas we cover.",
                '<ul class="contents">' + "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t, _, _ in AREAS) + "</ul>"
                + "".join(f'<div class="area" id="{a}"><h2>{t}</h2>{body}</div>' for a, t, _, body in AREAS))

LAWYERS = leaf("Our lawyers", f"{NAME} has eleven lawyers, supported by paralegals who know our clients as well as we do.", f"""
<p>Every matter has a lead lawyer whose direct number is in your engagement letter. They do the work themselves or supervise it closely, and they are the person you call with a question.</p>
<h2>Business and real estate</h2>
<p>Four partners and two associates who form companies, draft contracts, and handle purchases, sales and leases. Between them they have advised several hundred local businesses, many of them for more than a decade.</p>
<h2>Wills, trusts and estates</h2>
<p>Two partners and an associate who prepare estate plans and administer estates. They work closely with our business lawyers when a family business is part of the plan.</p>
<h2>Disputes, employment and family</h2>
<p>Two partners who handle litigation, employment matters for employers, and family cases. Both are experienced in mediation, which settles most of our disputes before they reach a courtroom.</p>
<h2>Joining the firm</h2>
<p>We occasionally have openings for associates and paralegals. Call the office manager on <a class="nowrap" href="tel:+18885550187">1-888-555-0187</a> to ask.</p>""")

FEES_ROWS = [
    ("First meeting, one hour, with written notes", "$250"),
    ("Forming a limited liability company", "from $1,200"),
    ("Operating or shareholder agreement", "from $1,800"),
    ("Reviewing a commercial lease", "from $750"),
    ("Residential purchase or sale", "from $1,100"),
    ("Will and powers of attorney, one person", "from $850"),
    ("Living trust package, a couple", "from $2,900"),
]

FEES = leaf("Fees", "Most of our work is done for a fixed fee agreed in advance. Here is how we charge, and some typical prices.", f"""
<h2>Fixed fees</h2>
<p>For work with a predictable scope we quote a single price. It covers the lawyer's time, ordinary copying and postage, and calls and emails about the matter. Filing fees and other costs paid to third parties are listed separately in the quote.</p>
<table class="fees">
  <thead><tr><th>Typical work</th><th>Fee</th></tr></thead>
  <tbody>{"".join(f"<tr><td>{w}</td><td>{f}</td></tr>" for w, f in FEES_ROWS)}</tbody>
</table>
<h2>Hourly work</h2>
<p>Disputes and larger transactions are hard to price in advance, so we bill them by the hour: $360 for partners, $250 for associates and $130 for paralegals. We give you a written estimate before starting and tell you straight away if it is likely to change.</p>
<h2>Invoices</h2>
<p>We bill monthly. Every invoice lists the work done, who did it, and how long it took. Invoices are due in 30 days and can be paid by check or bank transfer, or by card through the client portal.</p>""")

CONTACT = leaf("Contact", "Call the office to book a meeting. We meet clients at our office, by phone, or by video.", f"""
<dl class="lines">
  <div><dt>Main office</dt><dd><a href="{PHONE[1]}">{PHONE[0]}</a></dd><dd class="note">Weekdays, 8:30 am to 5:30 pm. New clients: ask for the intake team.</dd></div>
  <div><dt>Billing questions</dt><dd><a href="tel:+18885550188">1-888-555-0188</a></dd><dd class="note">Questions about an invoice or a payment.</dd></div>
  <div><dt>Existing clients</dt><dd><a href="/client-portal">Client portal</a></dd><dd class="note">Documents, messages and invoices for your matter. Your lead lawyer's direct number is in your engagement letter.</dd></div>
</dl>
<h2>Before you call</h2>
<p>Please don't send us documents or details of your situation until we have checked for conflicts of interest and agreed to act for you. We'll ask for a short description and the names of the other people involved when you call.</p>""")

PRIVACY = leaf("Privacy policy", f"How {NAME} handles personal information.", f"""
<p>This policy covers this website and the personal information the firm holds about clients and others involved in our matters.</p>
<h2>Information we hold</h2>
<p>For clients, we keep contact details, identity documents where the law requires them, and the information and documents needed for each matter. We also hold information about other people involved in a matter, such as the other side of a transaction.</p>
<p>This website keeps standard server logs (the address your request came from, the page and the time) for security, for 30 days.</p>
<h2>Confidentiality</h2>
<p>Everything you tell us about your matter is confidential and, in most cases, privileged. We share it only as needed to act for you, for example with a court or the other side's lawyers, or when the law requires it.</p>
<h2>How long we keep it</h2>
<p>We keep client files for at least seven years after a matter closes, and original wills until they are needed.</p>
<h2>Your rights</h2>
<p>You may ask for a copy of the personal information we hold about you, or ask us to correct it. Call the office on <span class="nowrap">{PHONE[0]}</span>.</p>
<p>Last updated February {YEAR}.</p>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>We couldn\'t sign you in with that email and password. Check them and try again, or call the office.</p>'
    return (head(f"Client portal | {NAME}", f"Sign in to the {NAME} client portal.") + f"""<body class="portal-page">
{letterhead("")}
<main id="main" class="portal-main">
  <form class="portal-box" method="post" action="/client-portal" data-demo>
    <h1>Client portal</h1>
    <p class="sub">Documents, messages and invoices for your matter.</p>
    {message.format(hidden="" if failed else " hidden")}
    <label for="email">Email address</label>
    <input id="email" name="email" type="email" autocomplete="username" required>
    <label for="password">Password</label>
    <input id="password" name="password" type="password" autocomplete="current-password" required>
    <button class="btn" type="submit">Sign in</button>
    <p class="portal-help">Your invitation to the portal comes from your lead lawyer. Locked out? Call <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
  </form>
</main>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", f"""<section class="oops"><div class="wrap">
<h1>Page not found</h1>
<p>The page you asked for isn't here. You may find what you need under <a href="/practice-areas">practice areas</a>, or call us on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
</div></section>""")

UNAVAILABLE = (head(f"Back shortly | {NAME}", "Scheduled maintenance.") + f"""<body>
<main id="main" class="oops"><div class="wrap">
<h1>Back shortly</h1>
<p>Our website is being updated. The office is open as usual on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
</div></main>
</body>
</html>
""")

PAGES = [
    ("/", "index.html", None, HOME, f"{NAME}: attorneys for businesses and families. Business law, real estate, wills and estates, employment and disputes."),
    ("/practice-areas", "practice-areas.html", "Practice areas", PRACTICE, f"The areas of law {NAME} practises."),
    ("/lawyers", "lawyers.html", "Our lawyers", LAWYERS, f"The lawyers of {NAME} and how they work."),
    ("/fees", "fees.html", "Fees", FEES, f"How {NAME} charges: fixed fees, hourly rates and invoices."),
    ("/contact", "contact.html", "Contact", CONTACT, f"How to reach {NAME} and book a first meeting."),
    ("/privacy", "privacy.html", "Privacy policy", PRIVACY, f"{NAME} privacy policy."),
]

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">'
           '<rect width="32" height="32" rx="4" fill="#7a2330"/>'
           '<path d="M16 7v18M10 25h12M8 11h16M8 11l-3 7h6zM24 11l-3 7h6z" stroke="#fff" stroke-width="1.6" fill="none" stroke-linejoin="round"/></svg>')


def build(kit):
    site = kit.Site(
        slug="law-firm",
        name="Law firm",
        description="A small general-practice law firm, with a client portal sign-in. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/client-portal", "client-portal.html", signin(failed=False))
    site.login("/client-portal", "client-portal-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/fees"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/client-portal"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("libre-caslon-text-400", "libre-caslon-text-700")
    return site
