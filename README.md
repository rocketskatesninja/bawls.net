<h1 align="center">bawls</h1>

<p align="center"><strong>A decoy website that bans the attackers it catches.</strong></p>

<p align="center">
A self-hosted honeypot for any Linux server you have root on. Scanners and exploit bots that hit
your bare IP or a spare domain land on a decoy website. bawls records what they try,
looks up who they are, and blocks the worst of them at the firewall, for every site on the server.
</p>

![The bawls console](docs/screenshots/console-overview.png)

<p align="center"><sub>Screenshots use fictional demo data from the documentation IP ranges, not real attackers.</sub></p>

---

## What it is

Every server on the internet is probed around the clock: bots try `/.env`, WordPress logins,
phpMyAdmin, old CVEs, SQL injection, SSH passwords. Most of it lands on 404 pages and is never seen.

bawls puts something there for them to find. Requests for your server's bare IP, for unknown
hostnames, or for a domain you set aside get a convincing website: a freshly installed server's
page, a network gateway's sign-in, a small business under a name you make up, or a site you
upload. With it come fake versions of the files and logins attackers look for. Every request is
recorded, with what the client sent and what it tried. Anything that sends a real exploit is
banned from the whole server for a week, on every port, so your real sites never see it again.

It all goes into a private console only you can reach. One install script sets it all up next to
the sites you already run, on Apache or nginx.

## Features

- **A decoy that looks real**: pick one of ten sites in the console. There's a fresh server's
  "It works!" page and a network gateway's sign-in. Seven ordinary small businesses (a software
  company, an IT provider, a web host, a law firm, an accountant, a dental practice and a
  property manager) go under a name you make up. Bawls Inc. (*Global Leaders in Spherical
  Solutions*) is the absurd one, with about thirty pages and an after-hours support chat. Each
  has a sign-in that never lets anyone in. Or upload your own site as a zip. It's served to the
  bare IP, unknown hostnames, or a domain of your choice.
- **Bait where attackers look**: fake WordPress and phpMyAdmin logins, a leaked `.env`,
  `.git/config`, AWS keys, an SSH key, Spring actuator and server-status pages, the PHPUnit
  `eval-stdin.php` probe. All fake, and every visit is recorded. The fake files carry the site's
  name and values made for your install, so they agree with the site and differ from every other
  bawls.
- **Bans on every port**: an exploit attempt (SQL injection, remote code execution, path
  traversal, a known-CVE probe) gets the source banned by fail2ban for 7 days, firewall-wide.
  Your own IP and the server's addresses are never banned, and neither is a genuine search-engine
  crawler (checked by DNS, not by its user agent).
- **Your real sites, too**: optionally, bawls reads the access logs of the other websites on the
  server and bans exploit attempts there exactly as it does on the decoy. Only the attacks are
  sent to bawls; your visitors' traffic is never stored.
- **Detections**: port scans, floods, brute force against SSH, RDP, Telnet,
  SMB, FTP and databases, web scans and exploit attempts, raised as alerts you can
  hide or dismiss.
- **What the patterns missed**: a weekly digest on the overview of decoy requests that matched no
  attack pattern but look like probing, ranked by how many addresses tried each, so a new exploit
  probe stands out. See [How attacks are recognised](#how-attacks-are-recognised).
- **A Wireshark-style event stream**: every decoy request and firewall drop in one live list,
  colour-coded by what it was. Narrow it with a display filter (`src == 203.0.113.9 && sig == sqli`),
  one-click presets, or a click on any source, signature, country or hour on the chart. Open an
  event to see its request layer by layer: headers in the order sent, form fields, and what it
  was caught as. Export everything the filter matches as CSV or JSON.
- **A live attack map**: a radar-style world map of where the last 24 hours came from, each place
  coloured by the worst thing it did. New contacts ping as they arrive; click one to filter by
  its country.
- **A firewall sensor**: if UFW is on, the connections it blocks are recorded too.
- **Activity per site**: a Sites panel lists the decoy and every site of yours that bawls watches, with
  events in the last 24 hours and 7 days, so a quiet site shows as quiet and not as missing. Click one
  to see its events.
- **Dossiers on attackers**: a one-line verdict up top (banned until when, how many exploit
  attempts, how long it's been around), then country, city and network from MaxMind GeoLite2
  (looked up on your server), reverse DNS, RDAP, AbuseIPDB, GreyNoise, Shodan InternetDB and the
  Tor exit list, pinned on a map that's bundled with bawls, so nothing about what you look at goes
  to a map provider.
- **What they typed**: every username and password sprayed at the fake logins, and which ones
  they keep coming back to. A password on the list of about 166,000 published common passwords is
  shown; any other might be someone's real one, so only its length and a keyed fingerprint are
  kept: enough to count repeats, never the text.
- **A console nobody else can find**: a private hostname, an IP allowlist, a secret sign-in path
  (everything else answers 404) and a strict Content Security Policy.
- **Easy to read**: hover any signature, alert rule or colour for what it means in plain English
  and whether it bans. Times are in your own time zone, keyboard shortcuts are a `?` away, and a
  text size setting scales the whole console up to 130%.
- **Alerts you notice**: new alerts slide in with a red glow, the browser tab shows how many are
  open, and an optional chirp sounds when one arrives. New high-severity alerts are also posted
  to a webhook (ntfy, Slack, Discord, anything that takes JSON).
- **Blocklist**: every address that raised an alert, which of them fail2ban is banning right now
  and when each ban ends, with a plain-text download for your other firewalls.
- **One installer**: Apache or nginx, Let's Encrypt, upgrades that roll back on failure, a health
  check and a clean uninstall.

## The console

<table>
<tr>
<td width="50%"><img src="docs/screenshots/console-stream.png" alt="The event stream, filtered, with an event opened"><br><sub>The event stream, filtered to exploit attempts, with one taken apart and explained</sub></td>
<td width="50%"><img src="docs/screenshots/console-lists.png" alt="Blocklist: who fail2ban is banning"><br><sub>Blocklist: who raised an alert, and who fail2ban is banning right now</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshots/console-osint-map.png" alt="Attackers on the map"><br><sub>OSINT: every address that knocked, on a map</sub></td>
<td width="50%"><img src="docs/screenshots/console-osint.png" alt="An attacker's dossier"><br><sub>A dossier: the verdict, then network, reputation, what the client sent and everything it tried</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshots/console-credentials.png" alt="Credentials tried"><br><sub>Credentials sprayed at the fake logins</sub></td>
<td width="50%"><img src="docs/screenshots/console-settings.png" alt="Settings"><br><sub>Settings: your time zone, the console's accent colour, its text size and the decoy site</sub></td>
</tr>
</table>

### Filtering the event stream

The overview's event stream takes a display filter, much like Wireshark's. Type one and press
Enter, or click almost anything on the page (a chart hour, a source, a signature, a country, a
probed path, an alert) to add it to the filter; Alt-click adds it as an exclusion.

```text
src == 203.0.113.9                          one address (ip matches either end)
ip == 203.0.113.0/24                        a /8, /16, /24 or /32 IPv4 range
sig in {sqli rce traversal cve_probe}       exploit attempts
path contains "wp-" && !(country == US)     WordPress probes from outside the US
ufw && dst.port in {22 3389}                firewall drops on SSH and RDP
time >= "2026-11-20 14:00" && time < "2026-11-20 15:00"
login && !banned                            login attempts from addresses not banned yet
```

| | Fields |
|---|---|
| Addresses, ports | `ip` `src` `dst` `port` `src.port` `dst.port` |
| Event | `proto` `action` `dir` `process` `no` `time` (in your display time zone) |
| HTTP | `site` (`decoy`, or one of your sites) `method` `path` `query` `ua` `http.host` `referer` `status` `sig` |
| Source | `country` `asn` `org` |
| Flags | `http` (any web request) `decoy` `ufw` `login` `banned`, used on their own |

Operators are `==` `!=` `contains` `<` `>` `<=` `>=` and `in {…}`, joined with `&&` `||` `!` and
parentheses. Wireshark's own names work too (`ip.src`, `tcp.dstport`, `http.request.uri`). A
comparison only matches events that have the field, so `path != "/"` skips firewall events while
`!(path == "/")` keeps them.

The filter also shows as chips under the bar (× takes one out), and the Quick presets add or
remove common terms: Exploits, Logins, Real sites, Last hour and Banned. `/` jumps to the filter.

Click a row to open it in the details pane, where every field has *filter* and *exclude*; arrow
keys move between rows. Rows are coloured by what they were (red for exploits, blue for logins,
amber for scans, dim for firewall drops), and the list holds still while your pointer is over it.
Each hour's bar on the chart above is split the same way, so one exploit shows even in a busy
hour. The chart switches between the last 24 hours and the last 7 days; clicking an hour filters
the stream to it, and clicking it again clears it.

**Export CSV** or **JSON**, in the stream's status bar, downloads every event the filter matches,
newest first, not only the rows on screen: CSV with the stream's columns and the full date, JSON
with each whole event.

## The decoy

![Settings: choosing the decoy site](docs/screenshots/console-decoy-site.png)

<p align="center"><sub>Settings → Decoy site: name the site, pick one of ten, or upload your own</sub></p>

The decoy shows one site at a time, and you choose it in the console under **Settings → Decoy
site**. A fresh install shows a plain "It works!" page until you give the site a name. Pick
another and the decoy switches within a couple of seconds, without a restart.

<table>
<tr>
<td width="50%"><img src="docs/screenshots/decoy-web-hosting.png" alt="The web host theme"><br><sub>A web host, with plans, a status page and a control panel sign-in</sub></td>
<td width="50%"><img src="docs/screenshots/decoy-law-firm.png" alt="The law firm theme"><br><sub>A law firm: practice areas, fees and a client portal</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshots/decoy-dental-clinic.png" alt="The dental practice theme"><br><sub>A family dental practice, with a patient portal</sub></td>
<td width="50%"><img src="docs/screenshots/decoy-property-management.png" alt="The property manager theme"><br><sub>A property manager: homes for rent and a resident and owner portal</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshots/decoy-home.png" alt="The Bawls Inc. home page"><br><sub>Bawls Inc., about thirty interlinked pages</sub></td>
<td width="50%"><img src="docs/screenshots/decoy-chat.png" alt="The after-hours support chat"><br><sub>Bawls Inc.'s support chat: always after hours</sub></td>
</tr>
</table>

The small businesses are ordinary on purpose: six to eight pages each (services or plans, fees,
about, contact, privacy) and a sign-in for clients, patients, residents or customers that always
fails. They're shown under the name you give the site and carry no real people, addresses or
logos. Their phone numbers are in the 555-0100 to 555-0199 range set aside for fiction.

Bawls Inc. covers products, solutions, pricing, the company, press, careers and a help center with
seven articles. Its customer sign-in always fails, and its support chat thinks for a few seconds
before explaining that everyone has gone home. Visitors who ask their system for reduced motion
get its pages without animation, and clients that don't run scripts, which is most bots, get
every word without it. Nothing typed into a built-in site's forms or chat leaves the visitor's
browser (see [Privacy](#privacy)).

The built-in sites are public, so someone who knows bawls can recognise one. A name of your own
helps; a site you upload, which nobody else has, is the strongest disguise. See
[The decoy site](#the-decoy-site) for names, uploads and building your own.

The decoy is a small Python program (standard library only) that runs as its own unprivileged
user in a tight systemd sandbox. It can't see your other sites, the console's files or any
home directory, and it only listens on `127.0.0.1` behind your web server. Every response is static,
so there is nothing for an attacker to actually exploit.

The console keeps to itself as well. It runs as its own user (`bawls`) in its own PHP-FPM pool,
not as the web server's user that your other sites share, so a break-in at one of those sites
can't read bawls' database or keys or add to its ban list. Run its commands as that user:
`sudo -u bawls php /var/www/bawls/artisan ...`.

## How attacks are recognised

Every request to the decoy, and every line the site-log sensor reads from your real sites, is
checked against the same patterns in `sensors/signatures.py`. The request is lower-cased and
checked both as sent and URL-decoded, so `%27%20or%201%3D1` counts the same as `' or 1=1`. The
first match labels it, most serious first:

| Label | What it looks for | Bans |
|---|---|---|
| `cve_probe` | Known exploits: Log4Shell `${jndi:`, PHPUnit `eval-stdin.php`, Laravel Ignition, Spring actuator, router, VPN and SAP endpoints, exposed AI-agent (MCP) servers | yes |
| `rce` | Shell injection: `;wget`, `\|sh`, `$(`, backticks | yes |
| `sqli` | `union select`, `' or 1=1`, `sleep(` | yes |
| `traversal` | `../`, `%2e%2e`, `/etc/passwd` | yes |
| `login` | Credentials posted to a login form | no |
| `dirbust` | Hunting for files: `.env`, `.git`, backups, cloud credentials, WordPress user lists | no |
| `scanner_ua` | Scanning tools, by user agent: curl, sqlmap, nuclei, nikto | no |
| `benign` | Nothing matched | no |

Whatever it asked for, an address that requests 12 or more different decoy pages within 5
minutes also raises a `web_scan` alert, without a ban. An address that tries 10 or more sign-ins
on the decoy's login pages within 5 minutes raises a `password_guessing` alert and is banned.

The general patterns (injection, traversal) catch new exploits that reuse familiar payloads. A new
bug exploited by simply requesting one particular page is only caught once that path is on the
list. That's what the overview's **Digest - Unrecognized probes** panel is for. It lists decoy requests
from the last 7 days that matched no pattern but look like probing: an unknown page, a query
string, an unusual method. Rows are ranked by how many addresses tried each one, and clicking a
row shows its requests in the event stream. Nobody legitimate visits the decoy, so anything near
the top is worth a look.

To add a pattern, edit `sensors/signatures.py` and add a case to `sensors/test_decoy_sensor.py`:

- **`CVE_PATHS`**: a page that only exists on one vulnerable product. It matches the exact path,
  so a real site's own pages can't trip it, and it bans.
- **`CVE_PROBE`, `RCE_MARKERS`, `SQLI_MARKERS`, `TRAVERSAL_MARKERS`**: text found anywhere in the
  request. These ban, so keep them specific.
- **`DIRBUST_MARKERS`**: file hunting and reconnaissance. Recorded and alerted, never banned.

Patterns ship with bawls, so a change reaches your server in a release. To use one sooner,
build your own release with `deploy/build-release.sh` and install that.

## Install

### Requirements

- A Debian or Ubuntu server with systemd, and root access. Tested on Ubuntu 26.04 and Debian 13.
  Older releases work if they have PHP 8.4.1 or newer (Debian 12's own PHP is too old; add a
  newer one first).
- Apache or nginx; Apache is installed if neither is.
- PHP 8.4.1 or newer with FPM, Python 3.10 or newer, and fail2ban for bans. The installer adds
  whatever is missing with apt and never upgrades what's already there.

### Quick start

Download the latest `bawls-<version>.tar.gz` and its `.sha256` from [Releases](../../releases),
then:

```bash
sha256sum -c bawls-<version>.tar.gz.sha256
tar -xzf bawls-<version>.tar.gz && cd bawls
cp bawls.conf.example bawls.conf
nano bawls.conf                     # at least CONSOLE_HOST and DECOY_MODE
sudo ./install.sh --config bawls.conf
```

The installer prints each change it makes, then runs a set of checks. When it finishes:

1. Add the hosts-file line it printed (`<server IP>  <CONSOLE_HOST>`) on each computer you'll use
   the console from. The console's hostname isn't in DNS, on purpose.
2. Read your sign-in path and password with `sudo cat /root/bawls-console.txt`.
3. Open `https://<CONSOLE_HOST>/<sign-in path>`. The certificate is self-signed, so your browser
   warns once.

Releases include everything they need (`vendor/` and the built front end), so the server needs
neither Composer nor Node.

### Configuration

Everything lives in `/etc/bawls/bawls.conf`, which the installer keeps (root-only). To change
something, edit it and run `sudo /var/www/bawls/install.sh` again. It only touches what changed,
and a config with a mistake is refused before it replaces the working one.

| Setting | Default | What it does |
|---|---|---|
| `INSTALL_DIR` | `/var/www/bawls` | Where the app lives. Its parent folder is hidden from the decoy. |
| `WEB_SERVER` | `auto` | `apache` or `nginx`; `auto` uses whichever the server runs. |
| `CONSOLE_HOST` | `bawls.admin` | The console's private hostname. Pick something unguessable. |
| `CONSOLE_ALLOW` | your SSH IP | Addresses (or CIDR ranges) allowed to reach the console. |
| `ADMIN_EMAIL` | `admin@<CONSOLE_HOST>` | The console login. Its password is generated for you. |
| `DECOY_MODE` | `catchall` | Where the decoy answers: `catchall`, `domain` or `both`. |
| `DECOY_DOMAINS` | | The decoy's domain(s), for `domain` and `both`. |
| `REPLACE_DEFAULT_VHOST` | `no` | Allow taking over a default site you've customised. |
| `LETSENCRYPT` | `no` | `yes` gets a certificate for `DECOY_DOMAINS`; certbot renews it. |
| `LETSENCRYPT_EMAIL` | | Optional contact address for your Let's Encrypt account. |
| `SITE_NAME` | | The decoy site's made-up company name. Without one it's the "It works!" page. |
| `THEME` | | A built-in theme's name, or the path to your own theme folder. Unset: the "It works!" page, or the software company once `SITE_NAME` is set. |
| `BAN` | `yes` | Ban exploit attempts on every port with fail2ban. |
| `BAN_TIME` | `7d` | How long a ban lasts (`12h`, `7d`, ...). |
| `NEVER_BLOCK` | | Addresses never to ban. Yours and the server's are always added. |
| `UFW_SENSOR` | `auto` | Record UFW's blocks; `auto` means only if UFW is active. |
| `SITE_LOGS` | | Your real sites' access logs to watch for exploit attempts, as `name=/path` pairs. |
| `SITE_BAN` | `yes` | Ban exploit attempts on those sites too; `no` only records and alerts. |
| `MAXMIND_LICENSE_KEY` | | A free key from MaxMind adds country, city and network. |
| `ALERT_WEBHOOK` | | Where to post new high-severity alerts. |
| `INSTALL_PACKAGES` | `yes` | Install missing packages with apt; `no` lists them and stops. |
| `PHP_VERSION` | | Which PHP to use (e.g. `8.5`) when the server has several. |
| `DECOY_PORT`, `INGEST_PORT` | `8088`, `9119` | Internal ports, on `127.0.0.1` only. |

Optional API keys for the dossiers (`ABUSEIPDB_KEY`, `GREYNOISE_KEY`) go in
`/var/www/bawls/.env`; the installer leaves them alone. A free AbuseIPDB key allows 1,000 lookups
a day, which bawls spends on addresses that raised an alert. GreyNoise answers about 25 lookups
a week without a key (50 with a free one), so it is asked only when you press a dossier's lookup
button; with a paid key, `BAWLS_GREYNOISE_AUTO=true` has it asked about every alerted address.

### Where the decoy answers

- **`catchall`** (recommended): anything that isn't one of your named sites. That means
  the bare IP, junk `Host` headers and most scanners. Your real sites keep answering their own
  names exactly as before. Debian's stock default page is replaced freely; a default site you
  made yourself is only taken over with `REPLACE_DEFAULT_VHOST=yes`, and comes back if you
  uninstall.
- **`domain`**: only the domains in `DECOY_DOMAINS`, over HTTPS if `LETSENCRYPT=yes`.
- **`both`**: the two together.

### Console access

The console only answers its private hostname, from the addresses in `CONSOLE_ALLOW` (anyone
else gets the web server's 403), and only at the secret sign-in path; every other path gets a
404 until you sign in. If your IP changes, SSH in from the new
one and run:

```bash
sudo /var/www/bawls/install.sh --allow-my-ip
```

That sets the allowlist to the IP you're connected from, and the never-ban list follows. From
anywhere else, an SSH tunnel works too. `127.0.0.1` is always allowed:

```bash
ssh -L 8443:127.0.0.1:443 you@your-server
# then open https://<CONSOLE_HOST>:8443/<sign-in path>, with <CONSOLE_HOST> -> 127.0.0.1 in your hosts file
```

### Bans

Only exploit attempts ban by default, because they need a real attack payload, so a curious
visitor clicking around never gets banned. [How attacks are recognised](#how-attacks-are-recognised)
lists which labels ban. Bans are kept in fail2ban's database and survive a
restart. The console's Blocklist page shows them: only root can ask fail2ban, so a small root timer
(`bawls-bans.timer`) copies the list to a file the console can read every minute. It only reads.

Two refinements keep bans both fair and effective:

- **A request sent from another site's page never bans.** Anyone can publish a link or an image
  that points at your site with an attack in its address, and every visitor to their page would
  send it without knowing. When a browser says a request came by way of another site (or its
  Referer does), bawls records it and raises the alert, but doesn't ban the sender. Name each
  site in `SITE_LOGS` by its domain so this works for your real sites too.
- **An IPv6 attacker is banned as a whole block.** One customer or server is given a /64 (more
  addresses than the whole IPv4 internet) and can use a new one for every request, so bawls bans
  the block, and counts the block against the decoy's flood cap. An address on your never-block
  list spares its whole block.

```bash
sudo fail2ban-client status bawls              # who is banned right now
sudo fail2ban-client set bawls unbanip <ip>    # lift one
```

### Bans from your real sites

Attackers who find one of your real sites by name (from DNS or the public certificate logs) can
skip the decoy entirely. To catch them there too, list those sites' access logs in
`/etc/bawls/bawls.conf` and run the installer again:

```bash
SITE_LOGS="example.com=/var/log/apache2/example.com_access.log shop.example.com=/var/log/apache2/shop_access.log"
SITE_BAN=yes
```

A small sandboxed sensor follows those logs (log rotation included) and checks each request with
the decoy's own exploit signatures. Only matching requests are sent to bawls; every other line,
your visitors' ordinary traffic, is read and dropped. A match is treated exactly like one on the
decoy: the same alert and the same ban on every port. Scans alone (`/wp-admin`, a curl user agent)
never ban, because a lost visitor or an uptime monitor can look like one. Set `SITE_BAN=no` for a
trial run: attempts on your sites are recorded and alerted, so you can see what they would ban,
but only the decoy bans. In the console, `site != decoy` shows them, or `site == example.com` one
site. The installer suggests your sites' logs when `SITE_LOGS` is empty. Your sites themselves
aren't changed: bawls only reads their logs.

### The decoy site

**Settings → Decoy site** lists every site the decoy can serve: the ten built-in ones, the sites
you've uploaded, and your own theme folder if `THEME` names one. Give the site a name (2 to 60
letters, digits, spaces and `& . , ' -`; make one up, don't use a real organisation's), pick a
site and save. The sites that show a company name stay disabled until it has one. The optional
domain is what pages call the site when a request came by IP address. What the console saves
wins over `THEME` and `SITE_NAME` in `bawls.conf`, which only set the starting point.

The bait (the fake WordPress and phpMyAdmin logins, `.env`, AWS keys and the rest) still looks
like what it pretends to be, but it carries the site's name and values made for your install, so
the two agree and no two installs look alike.

**Uploading a site.** Upload a `.zip` of a static website with an `index.html` at its top (or
in one folder), up to 20 MB; the console holds up to ten. bawls unpacks it safely: links, paths
that leave the folder, encrypted entries, and anything over 2,000 files or 100 MB unpacked are
refused.
Only pages and static files (stylesheets, scripts, images, fonts, text) are kept; anything else,
such as a `.php` file, is left out and listed. A zip that brings its own `theme.json` is used as
it is, once it passes the decoy's own checks. Otherwise bawls writes one. Every page answers at
its file name and at a clean URL (`/about` for `about.html`). Every form with a password field
that posts back to the site becomes a recorded sign-in, and plain 404 and 503 pages are added
if the site has none. It tells you what it found, and warns about files loaded from other
websites, forms that send elsewhere (those can't be recorded) and files it left out. Upload a
site you made or may use, not a copy of a real organisation's. The site being served can't be
deleted; pick another first.

**Building a theme.** A theme is a folder of static files plus a `theme.json` that maps clean
URLs to them:

```json
{
    "name": "Acme Widgets",
    "named": true,
    "pages": { "/": "index.html", "/about": "about.html", "/robots.txt": "robots.txt" },
    "logins": { "/signin": "signin-failed.html" },
    "not_found": "404.html",
    "unavailable": "503.html"
}
```

`logins` is optional. It names the paths your theme's sign-in forms post to, and the page a
POST there gets back (a failed sign-in). Those POSTs are recorded as login attempts and show on
the Credentials page. Give each sign-in form a `data-demo` attribute and a script that stops the
submit, as every built-in theme does, so a browser never sends what a visitor typed: only bots
post the form. Fields bawls knows to be secret (passwords, tokens and the like) are recorded as
described under [Privacy](#privacy); list any other field names to treat the same way in
`"secret_fields"`.

Pages (`.html`, `.txt`, `.xml`) can use four fill-ins, completed as they're served:
`{{site_name}}` (the name set in the console), `{{host}}` (the hostname the visitor asked for;
after a visit by IP address, the domain you set, if any), `{{origin}}` (`https://` plus that host,
handy in `robots.txt` and `sitemap.xml`) and `{{year}}`. A theme that uses `{{site_name}}` should
say `"named": true`, so the console asks for a name before picking it.

Other files in the theme folder (stylesheets, scripts, images, fonts) are served as they are.
Link them with a version, as in `/assets/site.css?v=3`, and change it whenever the file changes:
the decoy tells browsers to keep a versioned file for a year without checking again, so pages
don't flash unstyled on refresh.

The built-in themes are made with a small kit in `bin/theme-kit/`: each is one Python file in
`bin/theme-kit/themes/`, and `python3 bin/theme-kit/kit.py build NAME` writes it out to
`sensors/themes/NAME/`, stamping asset versions and keeping each paragraph's last words together.
`kit.py finish DIR` does the same to a theme you wrote by hand. Copy a built-in theme's file to
start your own. To serve it, zip the folder and upload it, or keep it outside `INSTALL_DIR`
(upgrades replace that folder) and set `THEME=/srv/acme-theme`; the installer checks a theme
before switching to it.

### Upgrade, check, uninstall

```bash
sudo ./install.sh                          # from a newer release: upgrade
sudo /var/www/bawls/install.sh --check     # health check; changes nothing
sudo /var/www/bawls/install.sh --uninstall           # remove bawls, keep its data
sudo /var/www/bawls/install.sh --uninstall --purge   # remove everything, data included
```

Before an upgrade, the installer backs up the code, database, `.env` and config. If anything
fails, it puts the previous version back by itself. An uninstall takes out the services, sites,
self-signed certificates and the fail2ban jail, and gives back any default site it took over.
`--purge` also deletes the Let's Encrypt certificate.

Upgrading from 0.5: an install that serves Bawls Inc. keeps serving it. The new sites are in
Settings → Decoy site.

Upgrading from 0.4 or earlier does three things once, by itself:

- The console moves to its own user (`bawls`) and PHP-FPM pool; its files change owner to match.
  Commands you used to run as the web server's user now run as `bawls`.
- fail2ban is restarted, because the jail's ban action changes so it can ban IPv6 blocks. Every
  jail's bans are put back from fail2ban's own database.
- Then run `sudo -u bawls php /var/www/bawls/artisan bawls:scrub-secrets` once. Earlier versions
  kept a sign-in's raw request body and some secret headers as they were sent; this masks the ones
  already stored (`--dry-run` shows how many first).

## Privacy

bawls is built to study attackers, not visitors.

- It records requests to the decoy, the connections your firewall blocks, and (if you turn on
  `SITE_LOGS`) the exploit attempts in your real sites' logs. Your sites' ordinary traffic is
  never stored.
- It reads only what a client sends anyway: headers, paths and form fields. The decoy runs no
  tracking or fingerprinting scripts.
- Only suspicious addresses are looked up, never ordinary visitors, and only through passive
  sources: no scans, no contact with the address itself.
- Typed passwords are kept only if they are on the common-password list; anything else is
  reduced to its length and a fingerprint keyed with the decoy's own secret, which the console's
  database never holds. The same goes for a secret anywhere else in a request: the form's raw
  body, `?password=` or `?token=` in a URL or Referer, `Authorization` (only its scheme is
  kept), cookies (only their names) and API-key headers.
- The web server keeps no access log for the decoy, so the decoy's masked record, with its own
  retention, is the only copy of what a visitor sent.
- The built-in sites' forms (sign-ins, and Bawls Inc.'s contact form, help search and password
  reset) and Bawls Inc.'s support chat never leave a visitor's browser: the page's script stops
  the submit, and the chat's replies are canned and written in the page. A test keeps network
  calls out of those scripts. Only clients that post the forms directly, which is what bots do,
  are recorded.
- A site you upload works as you wrote it. Whatever is posted to its sign-in is recorded like any
  other (passwords masked), so if real people might use the form, stop its submit as the built-in
  sites do.
- Ordinary page views, and firewall blocks from addresses that never raised an alert, are
  deleted after 7 days. Attack evidence is kept for 90 days. An alert, reviewed or not, is
  deleted 30 days after the last activity it recorded.
- The optional `/browser-check` page is a fingerprinting self-test that runs only when a
  visitor clicks to start it, after a clear notice. It is off unless you turn it on
  (`sudo -u bawls php /var/www/bawls/artisan bawls:browser-check on`).

## Development

```bash
composer install && npm ci && npm run build
cp .env.example .env && php artisan key:generate   # then set BAWLS_LOGIN_PATH to a secret slug
php artisan migrate
php artisan db:seed --class=DemoSeeder              # a fictional day of attacks (empty database only)
php artisan bawls:user you@example.com              # a console login
php artisan serve

php artisan test                                    # PHP tests
(cd sensors && pipx run pytest -q)                  # decoy and UFW sensor tests
python3 bin/theme-kit/kit.py build                  # rebuild the built-in decoy themes
deploy/build-release.sh                             # dist/bawls-<version>.tar.gz
```

The demo data uses only the IPv4 documentation ranges (RFC 5737) and documentation AS numbers
(RFC 5398), so none of it points at a real host.

## Built with

Laravel · Inertia · Vue 3 · Tailwind CSS · SQLite · MapLibre GL · MaxMind GeoLite2 · Python ·
fail2ban · Apache or nginx

## Contributors

- [rocketskatesninja](https://github.com/rocketskatesninja): creator and maintainer
- Claude, by [Anthropic](https://www.anthropic.com): code, tests and documentation, written with
  [Claude Code](https://claude.com/claude-code)

## License

Copyright © 2026 rocketskatesninja.

bawls is free software under the [GNU Affero General Public License v3.0](LICENSE). You may run,
study, share and change it. If you share a changed version, or run one that people reach over a
network, you must make its source available to them under the same licence.

---

<p align="center"><sub>bawls · AGPL-3.0</sub></p>
