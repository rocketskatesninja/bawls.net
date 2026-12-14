"""A small accounting and tax practice for individuals and small businesses:
services, a document checklist, fees, and a client document portal sign-in
for the decoy to record. Takes the site's name ({{site_name}}).

Look: ledger paper. Cool white, ink, indigo, ledger-blue rules and the red
margin line, used once, on the one memorable thing: the year's tax deadlines
set as a ledger page in the hero. Libre Franklin (OFL, self-hosted) with
tabular figures. No forms but sign-in, no people, no addresses, phone numbers
in the fictional 555-01xx range, and a "not tax advice" notice."""

NAME = "{{site_name}}"
YEAR = "{{year}}"
PHONE = ("1-888-555-0172", "tel:+18885550172")

NAV = [("Services", "/services"), ("Tax checklist", "/checklist"), ("Fees", "/fees"), ("About", "/about"), ("Contact", "/contact")]

MARK = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true">'
        '<rect x="4" y="3" width="22" height="24" rx="2" fill="#fff" stroke="#34408a" stroke-width="2"/>'
        '<path d="M9 3v24" stroke="#c8443a" stroke-width="1.6"/>'
        '<path d="M12 10h10M12 15h10M12 20h6" stroke="#34408a" stroke-width="2"/></svg>')

CSS = """\
@font-face { font-family: "Libre Franklin"; src: url(/assets/fonts/libre-franklin-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Libre Franklin"; src: url(/assets/fonts/libre-franklin-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }

:root {
  --paper: #f5f7fa; --sheet: #fff; --ink: #1e2233; --muted: #565c70; --rule: #d9dfea;
  --indigo: #34408a; --indigo-deep: #262f6b; --ledger: #cfd9ea; --margin: #c8443a; --tint: #eef1f8;
  --font: "Libre Franklin", system-ui, sans-serif;
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.0625rem/1.65 var(--font); font-variant-numeric: tabular-nums lining-nums; }
h1, h2, h3 { font-weight: 700; line-height: 1.15; margin: 0 0 .5em; text-wrap: balance; letter-spacing: -.01em; }
h1 { font-size: clamp(2.1rem, 4vw, 3.1rem); }
h2 { font-size: clamp(1.5rem, 2.5vw, 1.95rem); }
h3 { font-size: 1.15rem; margin-bottom: .3em; }
p { margin: 0 0 1em; text-wrap: pretty; }
a { color: var(--indigo); text-underline-offset: .18em; }
a:hover { color: var(--indigo-deep); }
:focus-visible { outline: 3px solid var(--indigo); outline-offset: 2px; }
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 24px; }
.skip { position: absolute; left: -999px; top: 8px; }
.skip:focus { left: 12px; z-index: 10; background: var(--sheet); padding: 8px 12px; }
.nowrap { white-space: nowrap; }

/* Header: name left, nav right, a ledger rule under it */
.top { background: var(--sheet); border-bottom: 3px double var(--ledger); }
.top-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 32px; min-height: 76px; }
.brand { display: flex; align-items: center; gap: 12px; min-width: 0; max-width: 360px; color: var(--ink); text-decoration: none; }
.brand svg { flex: none; }
.brand-text { min-width: 0; }
.brand strong { display: block; font-size: 1.2rem; line-height: 1.2; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.brand small { display: block; color: var(--muted); font-size: .85rem; }
.links { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 24px; }
.links a { color: var(--ink); text-decoration: none; white-space: nowrap; }
.links a:hover, .links a[aria-current="page"] { color: var(--indigo); text-decoration: underline; text-decoration-thickness: 2px; }
.links .portal { padding: 8px 14px; border: 1px solid var(--indigo); border-radius: 3px; color: var(--indigo); }
.links .portal:hover { background: var(--tint); text-decoration: none; }
@media (max-width: 960px) { .top-in { padding-top: 14px; padding-bottom: 14px; } .links { width: 100%; gap: 6px 20px; } }

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 46px; padding: 0 22px;
  border: 1px solid var(--indigo); border-radius: 3px; background: var(--indigo); color: #fff;
  font: 700 1rem/1 var(--font); text-decoration: none; white-space: nowrap; cursor: pointer; }
.btn:hover { background: var(--indigo-deep); border-color: var(--indigo-deep); color: #fff; }
.btn.plain { background: transparent; color: var(--indigo); }
.btn.plain:hover { background: var(--tint); }

/* Home: the year's deadlines as a ledger page */
.opening { padding: 60px 0 72px; }
.opening-in { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 64px; align-items: center; }
.lede { font-size: 1.2rem; color: var(--muted); max-width: 31em; }
.actions { display: flex; flex-wrap: wrap; gap: 12px; margin: 28px 0 0; }
.ledger { margin: 0; background: var(--sheet); border: 1px solid var(--rule); box-shadow: 6px 6px 0 var(--tint);
  background-image: linear-gradient(90deg, transparent 75px, var(--margin) 75px, var(--margin) 76px, transparent 76px); }
.ledger h2 { margin: 0; padding: 18px 20px 14px 92px; font-size: 1.15rem; border-bottom: 2px solid var(--ink); }
.ledger ol { margin: 0; padding: 0; list-style: none; }
.ledger li { display: grid; grid-template-columns: 76px minmax(0, 1fr); align-items: baseline; border-bottom: 1px solid var(--ledger); }
.ledger time { padding: 10px 0 10px 14px; font-weight: 700; color: var(--indigo); font-size: .95rem; white-space: nowrap; }
.ledger span { padding: 10px 20px 10px 16px; }
.ledger figcaption { padding: 12px 20px 14px 92px; color: var(--muted); font-size: .875rem; }
@media (max-width: 900px) { .opening { padding: 40px 0 56px; } .opening-in { grid-template-columns: minmax(0, 1fr); gap: 44px; } }

/* Sections */
.band { padding: 72px 0; background: var(--sheet); border-top: 1px solid var(--rule); }
.band.soft { background: var(--paper); }
.band-head { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: 24px 64px; }
.band-head > div > p { color: var(--muted); }
.services { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 48px; margin: 0; padding: 0; list-style: none; }
.services li { padding: 18px 0; border-top: 1px solid var(--rule); }
.services p { margin: 0; color: var(--muted); }
@media (max-width: 860px) { .band-head { grid-template-columns: minmax(0, 1fr); } .services { grid-template-columns: minmax(0, 1fr); } }
.year { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; margin: 0; padding: 0; list-style: none; counter-reset: q; }
.year li { padding-top: 14px; border-top: 3px solid var(--indigo); }
.year strong { display: block; margin-bottom: 4px; }
.year span { color: var(--muted); }
@media (max-width: 860px) { .year { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 520px) { .year { grid-template-columns: minmax(0, 1fr); gap: 22px; } }

/* Inner pages: title on the left, text on the right */
.sheet { padding: 56px 0 88px; }
.sheet-in { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: 32px 64px; align-items: start; }
.sheet-title { position: sticky; top: 24px; }
.sheet-title p { color: var(--muted); font-size: 1.1rem; }
.sheet-body { max-width: 42em; }
.sheet-body h2 { font-size: 1.35rem; margin-top: 1.8em; }
.sheet-body > h2:first-child { margin-top: 0; }
.sheet-body ul { padding-left: 1.2em; }
.sheet-body li + li { margin-top: .3em; }
@media (max-width: 860px) { .sheet { padding-top: 40px; } .sheet-in { grid-template-columns: minmax(0, 1fr); } .sheet-title { position: static; } }
.sheet-body .checklist { margin: 0 0 1.2em; padding: 0; list-style: none; }
.checklist li { display: grid; grid-template-columns: 22px minmax(0, 1fr); gap: 12px; padding: 9px 0; border-bottom: 1px solid var(--ledger); }
.checklist li + li { margin-top: 0; }
.checklist li::before { content: ""; width: 16px; height: 16px; margin-top: 4px; border: 2px solid var(--indigo); border-radius: 2px; }
table.fees { width: 100%; border-collapse: collapse; margin: 0 0 1.4em; background: var(--sheet); }
.fees th, .fees td { padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--ledger); vertical-align: top; }
.fees thead th { border-bottom: 2px solid var(--ink); font-size: .95rem; }
.fees td:last-child, .fees th:last-child { text-align: right; white-space: nowrap; }
.lines { margin: 0; }
.lines div { padding: 16px 0; border-bottom: 1px solid var(--rule); }
.lines dt { font-weight: 700; }
.lines dd { margin: 2px 0 0; }
.lines .num { font-size: 1.25rem; }
.lines .note { color: var(--muted); }

/* Footer */
.foot { background: var(--ink); color: #c5c9d8; padding: 44px 0 32px; font-size: .95rem; }
.foot-in { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 20px 40px; }
.foot strong { color: #fff; }
.foot nav { display: flex; flex-wrap: wrap; gap: 6px 22px; }
.foot a { color: #c5c9d8; }
.foot a:hover { color: #fff; }
.notice { margin: 22px 0 0; max-width: 60em; font-size: .875rem; color: #9ea4b8; }

/* Client document portal */
.vault { min-height: 100vh; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); background: var(--sheet); }
.vault-info { padding: 48px; background: var(--tint); border-right: 1px solid var(--rule); display: flex; flex-direction: column; gap: 32px; }
.vault-info h2 { font-size: 1.4rem; margin-top: auto; }
.vault-info ul { margin: 0 0 auto; padding-left: 1.2em; color: var(--muted); }
.vault-info li + li { margin-top: .4em; }
.vault-main { display: grid; place-items: center; padding: 48px 24px; }
.vault form { width: min(100%, 380px); }
.vault h1 { font-size: 1.9rem; margin-bottom: .2em; }
.vault .sub { color: var(--muted); }
label { display: block; margin: 16px 0 6px; font-weight: 700; font-size: .95rem; }
input[type=email], input[type=password] { width: 100%; min-height: 46px; padding: 0 12px; border: 1px solid #a7b0c4; border-radius: 3px;
  background: #fff; font: inherit; color: var(--ink); }
input:focus { border-color: var(--indigo); outline: 3px solid #d6dbf0; }
.vault button { width: 100%; margin-top: 24px; }
.form-msg { margin: 14px 0 0; padding: 12px 14px; background: #fbeae8; color: #8f2a22; border-left: 3px solid var(--margin); }
.vault-help { margin-top: 20px; color: var(--muted); font-size: .95rem; }
@media (max-width: 860px) { .vault { grid-template-columns: minmax(0, 1fr); grid-template-rows: auto 1fr; } .vault-info { padding: 24px; border-right: 0; border-bottom: 1px solid var(--rule); gap: 12px; } .vault-info h2, .vault-info ul { display: none; } }

/* Errors */
.oops { padding: 88px 0 120px; }
.oops p { max-width: 34em; color: var(--muted); font-size: 1.1rem; }
"""

DEADLINES = [
    ("Jan 15", "Fourth-quarter estimated tax payment for last year"),
    ("Jan 31", "Employers send W-2s; businesses send most 1099s"),
    ("Mar 15", "Partnership and S corporation returns, or an extension"),
    ("Apr 15", "Individual and C corporation returns, or an extension; first estimated payment"),
    ("Jun 15", "Second estimated payment"),
    ("Sep 15", "Third estimated payment; extended partnership and S corporation returns"),
    ("Oct 15", "Extended individual returns"),
]

SERVICES = [
    ("Personal tax returns", "Federal and state returns for employees, retirees, landlords and the self-employed."),
    ("Business tax returns", "Returns for sole proprietors, partnerships, S corporations and C corporations."),
    ("Bookkeeping", "Monthly books kept up to date, bank accounts reconciled, and a short report you can read."),
    ("Payroll", "Paychecks, payroll tax filings and year-end forms for businesses with up to 50 employees."),
    ("Tax planning", "A meeting before the year ends to time income, expenses and retirement contributions."),
    ("Letters from tax agencies", "We read the notice, tell you what it means, and answer it for you."),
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


BRAND = f'<a class="brand" href="/">{MARK}<span class="brand-text"><strong>{NAME}</strong><small>Accounting and tax</small></span></a>'


def top(current: str) -> str:
    here = ' aria-current="page"'
    links = "".join(f'<a href="{url}"{here if url == current else ""}>{label}</a>' for label, url in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    {BRAND}
    <nav class="links" aria-label="Main">{links}<a class="portal" href="/secure-files">Client portal</a></nav>
  </div>
</header>
"""


NOTICE = ("The information on this website is general and is not tax, legal or investment advice. Tax rules and deadlines "
          "change; talk to us about your own situation before acting on anything here.")

FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-in">
      <span><strong>{NAME}</strong> &nbsp; <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a></span>
      <nav aria-label="Footer"><a href="/services">Services</a><a href="/checklist">Tax checklist</a><a href="/fees">Fees</a><a href="/about">About</a><a href="/contact">Contact</a><a href="/privacy">Privacy</a></nav>
    </div>
    <p class="notice">&copy; {YEAR} {NAME}. {NOTICE}</p>
  </div>
</footer>
"""


def page(title: str | None, description: str, current: str, main: str) -> str:
    """A page with the site's header and footer. No title: the home page."""
    full_title = f"{NAME} | Accounting and tax for individuals and small businesses" if title is None else f"{title} | {NAME}"
    return (head(full_title, description) + "<body>\n" + top(current)
            + f'<main id="main">\n{main}\n</main>\n' + FOOT + "</body>\n</html>\n")


def sheet(heading: str, standfirst: str, body: str) -> str:
    return (f'<section class="sheet"><div class="wrap sheet-in"><div class="sheet-title"><h1>{heading}</h1><p>{standfirst}</p></div>'
            f'<div class="sheet-body">{body}</div></div></section>')


HOME = f"""<section class="opening"><div class="wrap opening-in">
  <div>
    <h1>Tax returns and books, done properly and on time</h1>
    <p class="lede">{NAME} prepares tax returns and keeps the books for individuals, families and small businesses. You get the same accountant every year, and answers in plain English.</p>
    <div class="actions"><a class="btn" href="{PHONE[1]}">Call {PHONE[0]}</a><a class="btn plain" href="/checklist">What to bring</a></div>
  </div>
  <figure class="ledger">
    <h2>The tax year at a glance</h2>
    <ol>{"".join(f"<li><time>{d}</time><span>{t}</span></li>" for d, t in DEADLINES)}</ol>
    <figcaption>Federal dates. When one falls on a weekend or holiday, it moves to the next business day.</figcaption>
  </figure>
</div></section>
<section class="band"><div class="wrap band-head">
  <div><h2>What we do</h2><p>Most clients start with their tax return. Many stay for the books, payroll and planning.</p><a href="/services">All services and what's included</a></div>
  <ul class="services">{"".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in SERVICES)}</ul>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>A year with us</h2>
  <ol class="year">
    <li><strong>January</strong><span>We send your organizer and a list of the documents to gather.</span></li>
    <li><strong>February to April</strong><span>Upload your documents. We prepare the return and go through it with you before filing.</span></li>
    <li><strong>Summer</strong><span>Estimated payments and any letters from tax agencies, handled as they come.</span></li>
    <li><strong>Autumn</strong><span>A planning meeting while there's still time to change this year's tax.</span></li>
  </ol>
</div></section>"""

SERVICES_PAGE = sheet("Services", "Tax and accounting for individuals, families and small businesses.", f"""
<h2>Personal tax returns</h2>
<p>We prepare federal and state returns for employees, retirees, landlords, investors and the self-employed. Every return is reviewed by a second accountant before we go through it with you, and we file it electronically once you've approved it.</p>
<h2>Business tax returns</h2>
<p>Returns for sole proprietors, partnerships, S corporations and C corporations, along with the state filings and annual reports that go with them.</p>
<h2>Bookkeeping</h2>
<ul><li>Bank and card accounts reconciled every month</li><li>Bills and invoices recorded</li><li>A monthly profit and loss report, with notes on anything unusual</li><li>Books ready for your tax return at year end</li></ul>
<h2>Payroll</h2>
<p>Paychecks by direct deposit, payroll tax deposits and quarterly filings, and W-2s and 1099s at year end, for businesses with up to 50 employees.</p>
<h2>Tax planning</h2>
<p>A meeting each autumn to look at the year so far and decide what to do before it ends: timing income and expenses, retirement contributions, and estimated payments.</p>
<h2>Letters from tax agencies</h2>
<p>If you receive a notice, send us a copy through the client portal. We'll tell you what it means, whether you need to do anything, and answer it for you. Most notices are settled with a single letter.</p>""")

CHECKLIST = sheet("Tax checklist", "What to gather for your personal tax return. Upload it through the client portal, or bring it to your appointment.", """
<h2>Everyone</h2>
<ul class="checklist"><li>Last year's tax return, if we didn't prepare it</li><li>Photo ID for you and your spouse</li><li>Social Security numbers and dates of birth for everyone on the return</li><li>Bank details for your refund or payment</li></ul>
<h2>Income</h2>
<ul class="checklist"><li>W-2s from every employer</li><li>1099s: interest, dividends, brokerage, retirement distributions, freelance work</li><li>Social Security statements</li><li>Records of income and expenses for a business or rental property</li><li>Records of any cryptocurrency you sold or exchanged</li></ul>
<h2>Deductions and credits</h2>
<ul class="checklist"><li>Mortgage interest (Form 1098) and property tax bills</li><li>Charitable donation receipts</li><li>Childcare costs and the provider's tax ID</li><li>Tuition statements (Form 1098-T) and student loan interest</li><li>Health insurance forms (1095-A if you bought insurance through the marketplace)</li><li>Estimated tax payments you made during the year</li></ul>
<h2>Changes this year</h2>
<ul class="checklist"><li>A move, marriage, divorce, new child or death in the family</li><li>Buying or selling a home or investment property</li><li>Starting or closing a business</li><li>Any letter from a tax agency</li></ul>""")

FEES_ROWS = [
    ("Personal return, wages and investments", "from $375"),
    ("Personal return with a rental property", "from $575"),
    ("Personal return with a small business", "from $650"),
    ("Partnership or S corporation return", "from $1,400"),
    ("Monthly bookkeeping", "from $325 a month"),
    ("Payroll, up to 10 employees", "from $95 a month"),
]

FEES = sheet("Fees", "We quote a fixed fee before we start, based on last year's return and what has changed.", f"""
<h2>Typical fees</h2>
<table class="fees"><thead><tr><th>Work</th><th>Fee</th></tr></thead>
<tbody>{"".join(f"<tr><td>{w}</td><td>{f}</td></tr>" for w, f in FEES_ROWS)}</tbody></table>
<p>The fee covers preparing and filing the return, a meeting to go through it, and answering questions about it during the year.</p>
<h2>What changes the fee</h2>
<ul><li>Extra state returns</li><li>Books that need work before the return can be prepared</li><li>Documents that arrive after the first week of April, which usually means an extension</li></ul>
<h2>Paying</h2>
<p>We send the invoice with your finished return. You can pay by card or bank transfer through the client portal, or by check.</p>""")

ABOUT = sheet(f"About {NAME}", "A small practice with a long client list, most of whom have been with us for years.", f"""
<p>{NAME} is an accounting and tax practice for individuals, families and owner-managed businesses. We prepare a few hundred returns each year and keep the books for several dozen businesses.</p>
<h2>How we work</h2>
<p>Each client has one accountant who prepares their return every year and knows their history. A second accountant reviews every return before it's filed.</p>
<p>We don't sell investments or insurance, and we don't earn commissions. Our only income is the fees our clients pay us.</p>
<h2>Your information</h2>
<p>Tax documents carry some of the most sensitive information you have. We exchange them only through the client portal or in person, never by ordinary email, and we'll never ask for a password or a payment by phone.</p>""")

CONTACT = sheet("Contact", "Call the office, or send a message through the client portal if you're already a client.", f"""
<dl class="lines">
  <div><dt>Office</dt><dd class="num"><a href="{PHONE[1]}">{PHONE[0]}</a></dd><dd class="note">Weekdays 9 am to 5 pm. From February to mid-April, also Saturdays 9 am to 1 pm.</dd></div>
  <div><dt>Payroll</dt><dd class="num"><a href="tel:+18885550173">1-888-555-0173</a></dd><dd class="note">Questions about a paycheck or a payroll filing.</dd></div>
  <div><dt>Existing clients</dt><dd class="num"><a href="/secure-files">Client portal</a></dd><dd class="note">Upload documents, sign forms and message your accountant.</dd></div>
</dl>
<h2>New clients</h2>
<p>We take on new clients until the end of January each year, and again from May. Call the office and we'll arrange a short meeting to see if we're a good fit.</p>""")

PRIVACY = sheet("Privacy policy", f"How {NAME} handles personal information.", f"""
<p>This policy explains what personal information we collect, how we use it, and how we protect it.</p>
<h2>Information we hold</h2>
<p>To prepare returns and keep books we hold your contact details, tax identification numbers, financial documents and the returns we prepare. We hold information about your family members and employees where it's needed for a return or payroll.</p>
<h2>How we use it</h2>
<p>Only to provide the services you've engaged us for and to meet our legal obligations. We do not use or disclose your tax return information for any other purpose without your written consent.</p>
<h2>How we protect it</h2>
<p>Documents are exchanged through the client portal, stored encrypted, and accessed only by the staff working for you. This website keeps standard server logs for security, for 30 days.</p>
<h2>How long we keep it</h2>
<p>We keep returns and the documents behind them for seven years, then delete them securely.</p>
<h2>Your rights</h2>
<p>You may ask for a copy of the information we hold about you, or ask us to correct it. Call the office on <span class="nowrap">{PHONE[0]}</span>.</p>
<p>Last updated January {YEAR}.</p>""")


def signin(failed: bool) -> str:
    message = '<p class="form-msg" role="alert"{hidden}>That email and password don\'t match a client account. Check them and try again.</p>'
    return (head(f"Client portal | {NAME}", f"Sign in to the {NAME} client portal.") + f"""<body>
<main id="main" class="vault">
  <div class="vault-info">
    {BRAND}
    <h2>Your documents, kept safe</h2>
    <ul><li>Upload tax documents securely</li><li>Review and sign your return</li><li>Download past returns</li><li>Pay your invoice</li></ul>
  </div>
  <div class="vault-main">
    <form method="post" action="/secure-files" data-demo>
      <h1>Client portal</h1>
      <p class="sub">Sign in to exchange documents with your accountant.</p>
      {message.format(hidden="" if failed else " hidden")}
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="username" required>
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <button class="btn" type="submit">Sign in</button>
      <p class="vault-help">New client, or locked out? Call the office on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
    </form>
  </div>
</main>
</body>
</html>
""")


NOT_FOUND = page("Page not found", "This page doesn't exist.", "", f"""<section class="oops"><div class="wrap">
<h1>Page not found</h1>
<p>There's nothing at this address. Try the <a href="/">home page</a>, or call the office on <a class="nowrap" href="{PHONE[1]}">{PHONE[0]}</a>.</p>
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
    ("/", "index.html", None, HOME, f"{NAME}: accounting and tax for individuals, families and small businesses."),
    ("/services", "services.html", "Services", SERVICES_PAGE, f"Tax returns, bookkeeping, payroll and tax planning from {NAME}."),
    ("/checklist", "checklist.html", "Tax checklist", CHECKLIST, "The documents to gather for your personal tax return."),
    ("/fees", "fees.html", "Fees", FEES, f"How {NAME} charges, with typical fees."),
    ("/about", "about.html", "About", ABOUT, f"About {NAME}."),
    ("/contact", "contact.html", "Contact", CONTACT, f"How to reach {NAME}."),
    ("/privacy", "privacy.html", "Privacy policy", PRIVACY, f"{NAME} privacy policy."),
]

FAVICON = MARK.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')


def build(kit):
    site = kit.Site(
        slug="accounting",
        name="Accounting and tax",
        description="A small accounting and tax practice, with a client document portal sign-in. Takes the site's name.",
        named=True,
    )
    for url, filename, title, main, description in PAGES:
        site.page(url, filename, page(title, description, url, main))
    site.page("/secure-files", "secure-files.html", signin(failed=False))
    site.login("/secure-files", "secure-files-failed.html", signin(failed=True))
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    site.flaky = ["/checklist"]
    site.basics([url for url, *_ in PAGES], FAVICON, private=["/secure-files"])
    site.file("assets/site.css", CSS)
    site.file("assets/site.js", kit.DEMO_FORMS_JS)
    site.font("libre-franklin-400", "libre-franklin-700")
    return site
