"""The decoy end to end: real requests to a decoy on a local port, and exactly
what it would send to the console. Run with pytest from the sensors directory."""

import http.client
import json
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import decoy_sensor  # noqa: E402
import outbox  # noqa: E402
from decoy_sensor import DecoyHandler, _State, clean_signal, kept_headers, mask_header, mask_query, password_key  # noqa: E402

SECRET = "Zq7-real-Passw0rd!"


class Decoy:
    """A decoy on 127.0.0.1 whose events are collected instead of posted."""

    def __init__(self) -> None:
        self.sent: list[dict] = []
        self.handled = threading.Event()
        state = _State()
        state.outbox = outbox.Outbox("u", "t", post=self._collect)

        def finish(handler: DecoyHandler) -> None:
            DecoyHandler.finish(handler)
            self.handled.set()

        handler = type("Handler", (DecoyHandler,), {"state": state, "finish": finish})
        self.state = state
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def _collect(self, url: str, token: str, events: list[dict]) -> str:
        outbox.encode({"events": events})   # must be encodable, as post_batch requires
        self.sent.extend(events)
        return outbox.SENT

    def request(self, method: str, path: str, body: bytes | None = None, headers: dict | None = None) -> int:
        return self.fetch(method, path, body, headers)[0]

    def fetch(self, method: str, path: str, body: bytes | None = None,
              headers: dict | None = None) -> tuple[int, str]:
        self.handled.clear()
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_address[1], timeout=5)
        connection.request(method, path, body=body, headers=headers or {})
        response = connection.getresponse()
        status, text = response.status, response.read().decode("utf-8", "replace")
        connection.close()
        # The decoy answers first and records after: wait until it has done
        # both, so events come out in the order the requests went in.
        assert self.handled.wait(5), "the decoy never finished with the request"
        return status, text

    def events(self) -> list[dict]:
        """The events recorded so far, oldest request first."""
        self.state.flush()
        return self.sent

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


@pytest.fixture
def decoy(monkeypatch):
    monkeypatch.setenv("TRIPWIRE_TOKEN", "test-token")
    running = Decoy()
    yield running
    running.close()


def test_a_typed_password_is_stored_nowhere_in_the_event(decoy):
    form = f"log=bob&pwd={SECRET}&wp-submit=Log+In".encode()
    decoy.request("POST", f"/wp-login.php?redirect_to=%2F&password={SECRET}", form, {
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"Basic {SECRET}",
        "Cookie": f"session={SECRET}; theme=dark",
        "X-Api-Key": SECRET,
        "Referer": f"https://example.com/login?token={SECRET}&next=/",
    })

    [event] = decoy.events()
    raw = event["raw"]
    assert SECRET not in json.dumps(event)
    # What's kept still tells the story: who, where, and a fingerprint to count repeats.
    assert raw["form"]["log"] == "bob" and raw["form"]["pwd"].startswith("[masked:18 chars #")
    assert raw["body_excerpt"].startswith("log=bob&pwd=%5Bmasked")
    assert raw["query"].startswith("redirect_to=%2F&password=%5Bmasked")
    assert raw["headers"]["Authorization"] == "Basic [masked:18 chars]"
    assert raw["headers"]["Cookie"] == "session=[masked]; theme=[masked]"
    assert raw["headers"]["X-Api-Key"] == "[masked:18 chars]"
    assert raw["referer"].startswith("https://example.com/login?token=%5Bmasked")
    assert raw["login_attempt"] is True and raw["signature"] == "login"


def test_a_common_password_and_an_ordinary_query_are_kept_as_sent(decoy):
    decoy.request("POST", "/wp-login.php", b"log=admin&pwd=123456", {"Content-Type": "application/x-www-form-urlencoded"})
    decoy.request("GET", "/?url=.env&x=%2e%2e")

    login, probe = decoy.events()
    assert login["raw"]["form"]["pwd"] == "123456" and login["raw"]["body_excerpt"] == "log=admin&pwd=123456"
    assert probe["raw"]["query"] == "url=.env&x=%2e%2e"


def test_a_burst_of_huge_headers_cant_stop_the_decoy_reporting(decoy, monkeypatch):
    monkeypatch.setattr(outbox, "BATCH_BYTES", 20_000)
    for _ in range(10):
        decoy.request("GET", "/", headers={f"X-{'n' * 300}-{i}": "\xff" * 500 for i in range(40)})
    decoy.request("GET", "/after")

    events = decoy.events()
    assert len(events) == 11 and events[-1]["raw"]["path"] == "/after"
    for event in events:
        assert len(outbox.encode(event)) < 30_000
        assert all(len(name) <= decoy_sensor.HEADER_NAME_CAP for name in event["raw"]["headers"])


def test_static_assets_are_served_and_not_recorded(decoy):
    assert decoy.request("GET", "/assets/site.css") == 200
    assert decoy.request("GET", "/pricing") == 200
    assert [event["raw"]["path"] for event in decoy.events()] == ["/pricing"]


def test_header_masking_rules():
    key = password_key("t")
    assert mask_header("Authorization", "Bearer abc.def", set(), key) == "Bearer [masked:7 chars]"
    assert mask_header("authorization", "opaque", set(), key) == "[masked:6 chars]"
    assert mask_header("Cookie", "a=1; b=2", set(), key) == "a=[masked]; b=[masked]"
    assert mask_header("X-Auth-Token", "t0k3n", set(), key) == "[masked:5 chars]"
    assert mask_header("User-Agent", "curl/8", set(), key) == "curl/8"
    assert "s3cret" not in mask_header("Referer", "https://a.example/?token=s3cret", set(), key)
    kept = kept_headers([("A" * 500, "v")] + [(f"H{i}", "x" * 500) for i in range(60)], set(), key)
    assert len(kept[0][0]) == decoy_sensor.HEADER_NAME_CAP
    assert sum(len(n) + len(v) for n, v in kept) <= decoy_sensor.HEADERS_TOTAL_CAP


def test_query_masking_touches_only_secret_parameters():
    key = password_key("t")
    assert mask_query("a=1&b=%2e%2e", set(), key) == "a=1&b=%2e%2e"
    assert mask_query("user=bob&password=123456", {"123456"}, key) == "user=bob&password=123456"
    assert "hunter2xyz" not in mask_query("user=bob&api_key=hunter2xyz", set(), key)


def test_browser_check_signals_are_reduced_to_plain_values():
    assert clean_signal(float("nan")) is None and clean_signal(float("inf")) is None
    assert clean_signal({"nested": {"deep": 1}}) is None
    assert clean_signal("\ud800ok") == "?ok"
    assert clean_signal(["10.0.0.1", 5, "x" * 500]) == ["10.0.0.1", "x" * 100]
    assert clean_signal(8) == 8 and clean_signal(True) is True


def test_uncommon_verbs_are_probes_and_are_recorded(decoy):
    assert decoy.request("PROPFIND", "/") == 200
    assert decoy.request("PATCH", "/api/users/1", b"{}") == 404
    decoy.request("CONNECT", "example.com:443")

    events = decoy.events()
    assert [(e["raw"]["method"], e["raw"]["path"]) for e in events] == [
        ("PROPFIND", "/"), ("PATCH", "/api/users/1"), ("CONNECT", "example.com:443"),
    ]


def test_an_exploit_url_followed_from_another_site_is_marked_cross_site(decoy):
    browser = "Mozilla/5.0 (X11; Linux x86_64) Firefox/133.0"
    decoy.request("GET", "/?q=../../etc/passwd", headers={"User-Agent": browser, "Referer": "https://forum.example/thread/9"})
    decoy.request("GET", "/?q=../../etc/passwd", headers={"User-Agent": browser})

    planted, direct = decoy.events()
    assert planted["raw"]["signature"] == "traversal" and planted["raw"]["cross_site"] is True
    assert direct["raw"]["signature"] == "traversal" and "cross_site" not in direct["raw"]


def test_a_request_the_web_server_refused_is_recorded_as_it_was_sent(decoy):
    # The proxy's 400 page: a GET of the error route, carrying the request line it refused.
    status = decoy.request("GET", "/__refused", headers={
        "X-Bawls-Refused": "POST /uploads/../../../.env?token=abc HTTP/1.1",
        "X-Forwarded-For": "203.0.113.9", "User-Agent": "probe/1",
    })

    (event,) = decoy.events()
    raw = event["raw"]
    assert status == 400
    assert event["src_ip"] == "203.0.113.9"
    assert (raw["method"], raw["path"], raw["status"], raw["signature"]) == ("POST", "/uploads/../../../.env", 400, "traversal")
    assert raw["decoy"] == "refused" and raw["user_agent"] == "probe/1"
    assert "X-Bawls-Refused" not in json.dumps(event)


def test_the_servers_own_refused_request_is_answered_and_not_recorded(decoy):
    # No X-Forwarded-For: it came from the server itself, the installer's health check.
    assert decoy.request("GET", "/__refused", headers={"X-Bawls-Refused": "GET /a/../../bawls-check HTTP/1.1"}) == 400
    assert decoy.request("GET", "/after") == 404

    assert [e["raw"]["path"] for e in decoy.events()] == ["/after"]


def test_the_refused_route_is_an_ordinary_path_without_a_trusted_proxys_header(decoy):
    assert decoy.request("GET", "/__refused", headers={"X-Forwarded-For": "203.0.113.9"}) == 404
    decoy.state.trusted_proxy = "192.0.2.1"   # the peer (127.0.0.1) is no longer the proxy
    assert decoy.request("GET", "/__refused", headers={"X-Bawls-Refused": "GET /a/../../.env HTTP/1.1"}) == 404

    assert [(e["raw"]["path"], e["raw"]["signature"]) for e in decoy.events()] == [("/__refused", "benign")] * 2


# --- the site the console picks -----------------------------------------------

def _theme(root: Path, title: str) -> Path:
    """A small theme whose home page says its own title and the site's name."""
    root.mkdir(parents=True)
    (root / "index.html").write_text(f"<h1>{title}</h1><p>{{{{site_name}}}} at {{{{host}}}}</p>")
    (root / "404.html").write_text("<h1>Not here</h1>")
    (root / "503.html").write_text("<h1>Busy</h1>")
    (root / "theme.json").write_text(json.dumps(
        {"name": title, "pages": {"/": "index.html"}, "not_found": "404.html", "unavailable": "503.html"}))
    return root


def _pick(decoy: Decoy, site_file: Path, **site: str) -> None:
    """What the console does: write site.json; the decoy follows on its next look."""
    site_file.parent.mkdir(parents=True, exist_ok=True)
    site_file.write_text(json.dumps(site))
    decoy.state._site_checked = float("-inf")   # skip the 2 s wait between looks


def test_the_decoy_follows_the_site_the_console_picks(decoy, no_site_file):
    assert "Bawls Inc." in decoy.fetch("GET", "/")[1]           # no site file: the installer's theme
    _theme(no_site_file.parent / "themes" / "mine", "Uploaded")
    _pick(decoy, no_site_file, theme="upload:mine", name="Northbeam Software", domain="northbeam.test")

    status, page = decoy.fetch("GET", "/", headers={"Host": "www.northbeam.test:443"})
    assert status == 200 and page == "<h1>Uploaded</h1><p>Northbeam Software at www.northbeam.test</p>"
    _, env = decoy.fetch("GET", "/.env", headers={"Host": "127.0.0.1"})   # came by address: the domain
    assert 'APP_NAME="Northbeam Software"' in env and "APP_URL=https://northbeam.test\n" in env
    assert "bawls" not in env.lower()


def test_a_site_that_cant_be_served_leaves_the_current_one_up(decoy, no_site_file, capsys):
    _theme(no_site_file.parent / "themes" / "good", "Good")
    _pick(decoy, no_site_file, theme="upload:good", name="Northbeam Software")
    assert "<h1>Good</h1>" in decoy.fetch("GET", "/")[1]

    broken = _theme(no_site_file.parent / "themes" / "broken", "Broken")
    (broken / "404.html").unlink()
    _pick(decoy, no_site_file, theme="upload:broken", name="Other Name")
    assert "<h1>Good</h1><p>Northbeam Software" in decoy.fetch("GET", "/")[1]
    _pick(decoy, no_site_file, theme="../../etc")
    assert "<h1>Good</h1>" in decoy.fetch("GET", "/")[1]
    assert "decoy site unchanged" in capsys.readouterr().err

    no_site_file.unlink()   # the console's choices gone: back to the installer's theme
    decoy.state._site_checked = float("-inf")
    assert "Bawls Inc." in decoy.fetch("GET", "/")[1]


def test_the_site_file_is_looked_at_once_every_couple_of_seconds(decoy, no_site_file):
    _theme(no_site_file.parent / "themes" / "mine", "Uploaded")
    decoy.fetch("GET", "/")   # a look just happened
    no_site_file.write_text(json.dumps({"theme": "upload:mine"}))
    assert "Bawls Inc." in decoy.fetch("GET", "/")[1]   # not seen yet
    decoy.state._site_checked -= decoy_sensor.SITE_RECHECK_SECONDS
    assert "<h1>Uploaded</h1>" in decoy.fetch("GET", "/")[1]


def test_bawls_inc_keeps_its_own_name_whatever_the_site_is_called(decoy, no_site_file):
    _pick(decoy, no_site_file, theme="bawls-inc", name="Northbeam Software")
    _, env = decoy.fetch("GET", "/.env")
    assert 'APP_NAME="Bawls Inc."' in env and "DB_DATABASE=bawls_" in env


def test_a_company_theme_waits_for_a_name_and_takes_it_escaped(decoy, no_site_file):
    _pick(decoy, no_site_file, theme="software-company")             # no name anywhere: not served
    assert "Bawls Inc." in decoy.fetch("GET", "/")[1]
    _pick(decoy, no_site_file, theme="software-company", name="Smith & O'Neil")
    status, page = decoy.fetch("GET", "/pricing")
    assert status == 200 and "<title>Pricing | Smith &amp; O&#x27;Neil</title>" in page
    assert decoy.fetch("POST", "/signin", b"email=a%40b.c&password=x",
                       {"Content-Type": "application/x-www-form-urlencoded"})[0] == 200
    events = decoy.events()
    assert events[-1]["raw"]["login_attempt"] is True and events[-1]["raw"]["decoy"] == "signin-failed.html"


def test_an_uploaded_zip_is_served_with_its_sign_in_recorded(decoy, no_site_file, tmp_path):
    import zipfile

    import site_upload

    zipped = tmp_path / "upload.zip"
    with zipfile.ZipFile(zipped, "w") as archive:
        archive.writestr("acme/index.html", "<h1>{{site_name}}</h1>")
        archive.writestr("acme/about.html", "<h1>About</h1>")
        archive.writestr("acme/css/site.css", "h1 { color: navy }")
        archive.writestr("acme/portal.html",
                         '<form method="post" action="/portal/session"><input name="user"><input type="password" name="pw"></form>')
    (no_site_file.parent / "themes").mkdir(parents=True)   # the console's uploads folder
    site_upload.make_theme(zipped, no_site_file.parent / "themes" / "acme", "Acme")
    _pick(decoy, no_site_file, theme="upload:acme", name="Acme Widgets")

    assert decoy.fetch("GET", "/") == (200, "<h1>Acme Widgets</h1>")
    assert decoy.fetch("GET", "/about")[0] == 200
    assert decoy.fetch("GET", "/css/site.css") == (200, "h1 { color: navy }")
    assert decoy.fetch("GET", "/nope")[0] == 404
    assert decoy.fetch("POST", "/portal/session", b"user=bob&pw=hunter2-not-common",
                       {"Content-Type": "application/x-www-form-urlencoded"})[0] == 200
    login = decoy.events()[-1]["raw"]
    assert login["path"] == "/portal/session" and login["decoy"] == "portal.html"
    assert login["login_attempt"] is True and "hunter2" not in json.dumps(login)
