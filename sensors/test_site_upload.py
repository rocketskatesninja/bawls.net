"""Uploaded sites: a zip becomes a theme the decoy serves, or is refused with a reason."""

import json
import stat
import zipfile

import pytest

import site_upload
from decoy_sensor import load_theme, resolve_route

PAGE = "<!doctype html><title>{0}</title><h1>{0}</h1>"


def make_zip(path, files, links=(), encrypted=()):
    """A zip of files (name -> text or bytes), plus link entries, and with
    every entry flagged as password-protected if encrypted (zipfile won't
    write that flag, so it's set in the bytes)."""
    with zipfile.ZipFile(path, "w") as archive:
        for name, content in files.items():
            archive.writestr(name, content)
        for name in links:
            info = zipfile.ZipInfo(name)
            info.external_attr = (stat.S_IFLNK | 0o777) << 16
            archive.writestr(info, "/etc/passwd")
    if encrypted:
        data = bytearray(path.read_bytes())
        for signature, offset in ((b"PK\x03\x04", 6), (b"PK\x01\x02", 8)):
            at = data.find(signature)
            while at != -1:
                data[at + offset] |= 0x1
                at = data.find(signature, at + 4)
        path.write_bytes(bytes(data))
    return path


@pytest.fixture
def upload(tmp_path):
    """Upload files and get (summary, theme folder)."""
    def run(files, **kwargs):
        dest = tmp_path / "site"
        summary = site_upload.make_theme(make_zip(tmp_path / "upload.zip", files, **kwargs), dest, "My site")
        return summary, dest
    return run


def theme_json(dest):
    return json.loads((dest / "theme.json").read_text())


def test_a_zipped_folder_becomes_a_theme_the_decoy_serves(upload):
    summary, dest = upload({
        "mysite/index.html": PAGE.format("Home"),
        "mysite/about.html": PAGE.format("About"),
        "mysite/docs/index.html": PAGE.format("Docs"),
        "mysite/docs/setup.htm": PAGE.format("Setup"),
        "mysite/css/site.css": "body { color: #222 }",
        "mysite/img/logo.png": b"\x89PNG\r\n\x1a\n",
        "mysite/robots.txt": "User-agent: *\n",
        "mysite/.DS_Store": b"\0",
        "__MACOSX/mysite/._index.html": b"\0",
    })

    assert theme_json(dest)["pages"] == {
        "/": "index.html", "/index.html": "index.html",
        "/about.html": "about.html", "/about": "about.html",
        "/docs/": "docs/index.html", "/docs": "docs/index.html", "/docs/index.html": "docs/index.html",
        "/docs/setup.htm": "docs/setup.htm", "/docs/setup": "docs/setup.htm",
        "/robots.txt": "robots.txt",
    }
    assert summary == {"name": "My site", "pages": 5, "sign_ins": 0, "files": 7,
                       "theme_json": "made", "named": False, "warnings": []}
    theme = load_theme(dest)
    assert resolve_route("/about", theme) == (200, "about.html", "page")
    assert resolve_route("/nope", theme) == (404, "404.html", "error")
    # The plain server pages, since it brought none of its own.
    assert "Not Found" in (dest / "404.html").read_text()
    assert (dest / "503.html").is_file()
    assert not (dest / ".DS_Store").exists() and not (dest / "__MACOSX").exists()


def test_what_it_unpacks_the_decoy_can_read(upload):
    _, dest = upload({"index.html": PAGE.format("Home"), "css/site.css": "p {}"})

    assert stat.S_IMODE(dest.stat().st_mode) == 0o755
    assert stat.S_IMODE((dest / "css").stat().st_mode) == 0o755
    assert stat.S_IMODE((dest / "css/site.css").stat().st_mode) == 0o644
    assert stat.S_IMODE((dest / "theme.json").stat().st_mode) == 0o644


def test_a_password_form_that_posts_here_becomes_a_sign_in(upload):
    form = '<form method="{0}" action="{1}"><input name="user"><input type="Password" name="pw"></form>'
    summary, dest = upload({
        "index.html": PAGE.format("Home"),
        "portal.html": form.format("POST", "/account/sign-in"),
        "members/login.html": form.format("post", ""),
        "lookup.html": form.format("get", "/lookup"),
        "admin.html": form.format("post", "/login"),   # the decoy's own bait page answers there
    })

    assert theme_json(dest)["logins"] == {
        "/account/sign-in": "portal.html",
        "/members/login.html": "members/login.html",
    }
    assert summary["sign_ins"] == 2
    # However the site names them, what's typed there is masked like a password.
    assert theme_json(dest)["secret_fields"] == ["pw"]
    theme = load_theme(dest)
    assert resolve_route("/account/sign-in", theme, "POST") == (200, "portal.html", "page")


def test_pages_never_take_the_decoys_bait_addresses(upload):
    _, dest = upload({
        "index.html": PAGE.format("Home"),
        "login.html": PAGE.format("Sign in"),
        "admin/index.html": PAGE.format("Admin"),
    })

    pages = theme_json(dest)["pages"]
    assert "/login" not in pages and "/admin" not in pages and "/admin/" not in pages
    assert pages["/login.html"] == "login.html"
    assert pages["/admin/index.html"] == "admin/index.html"


def test_it_tells_the_owner_what_the_decoy_cant_do_with_the_site(upload):
    summary, _ = upload({
        "index.html": (
            '<link rel="stylesheet" href="https://cdn.example.net/kit.css">'
            '<link rel="canonical" href="https://www.example.com/">'
            '<script src="//scripts.example.org/app.js"></script>'
            '<a href="https://elsewhere.example/">a link is fine</a>'
            '<form method="post" action="https://forms.example.com/send"><input name="email"></form>'
        ),
        "contact.html": '<form method="post" action="/contact.php"><textarea name="message"></textarea></form>',
        "css/fonts.css": "@import url('https://fonts.example.org/css?family=X'); p { background: url(/img/a.png) }",
        "contact.php": "<?php mail(); ?>",
        "README.md": "# My site",
        "img/My Photo.jpg": b"\xff\xd8",
    })

    assert len(summary["warnings"]) == 4
    warnings = " ".join(summary["warnings"])
    assert "cdn.example.net, fonts.example.org, scripts.example.org" in warnings
    assert "www.example.com" not in warnings and "elsewhere.example" not in warnings
    assert "send to another website (forms.example.com)" in warnings
    assert "aren't sign-ins (contact.html)" in warnings
    assert "Left out 3 files" in warnings and "README.md, contact.php, img/My Photo.jpg" in warnings


@pytest.mark.parametrize("files, links, encrypted, reason", [
    ({"index.html": "x", "../escape.html": "x"}, (), (), "points outside the site"),
    ({"index.html": "x", "/etc/cron.d/x.html": "x"}, (), (), "points outside the site"),
    ({"index.html": "x", "css\\site.css": "x"}, (), (), "points outside the site"),
    ({"index.html": "x"}, ("css/site.css",), (), "is a link"),
    ({"index.html": "x"}, (), True, "password-protected"),
    ({"about.html": "x", "docs/index.html": "x"}, (), (), "no index.html at the top"),
    ({"a/index.html": "x", "b/index.html": "x"}, (), (), "no index.html at the top"),
])
def test_a_zip_that_isnt_a_plain_site_is_refused(upload, files, links, encrypted, reason):
    with pytest.raises(site_upload.UploadError, match=reason):
        upload(files, links=links, encrypted=encrypted)


def test_a_name_in_the_zip_twice_is_refused(tmp_path):
    path = tmp_path / "twice.zip"
    with zipfile.ZipFile(path, "w") as archive, pytest.warns(UserWarning):
        archive.writestr("index.html", "x")
        archive.writestr("index.html", "y")
    with pytest.raises(site_upload.UploadError, match="in the zip twice"):
        site_upload.make_theme(path, tmp_path / "site", "Twice")


def test_a_site_too_big_to_unpack_is_refused(upload, monkeypatch):
    monkeypatch.setattr(site_upload, "MAX_FILES", 3)
    with pytest.raises(site_upload.UploadError, match="more than 3 files"):
        upload({"index.html": "x", "a.html": "x", "b.html": "x", "c.html": "x"})

    monkeypatch.setattr(site_upload, "MAX_BYTES", 1000)
    with pytest.raises(site_upload.UploadError, match="Unpacked, the site is over"):
        upload({"index.html": "x" * 1001})


def test_a_theme_json_it_brings_is_kept_but_must_pass_the_decoys_checks(upload, tmp_path):
    theme = {"name": "Kit-built", "pages": {"/": "index.html"}, "not_found": "index.html",
             "unavailable": "index.html", "named": True}
    summary, dest = upload({"index.html": "{{site_name}}", "theme.json": json.dumps(theme)})
    assert summary["theme_json"] == "included" and summary["named"] is True
    assert theme_json(dest) == theme

    del theme["not_found"]
    with pytest.raises(site_upload.UploadError, match="theme.json can't be used"):
        site_upload.make_theme(make_zip(tmp_path / "broken.zip", {"index.html": "x", "theme.json": json.dumps(theme)}),
                               tmp_path / "broken", "Broken")


def test_from_the_console_it_prints_a_summary_or_one_line_and_leaves_nothing_behind(tmp_path, capsys):
    good = make_zip(tmp_path / "good.zip", {"index.html": PAGE.format("Home")})
    assert site_upload.main([str(good), str(tmp_path / "good"), "Good"]) == 0
    assert json.loads(capsys.readouterr().out)["name"] == "Good"

    bad = make_zip(tmp_path / "bad.zip", {"index.html": "x", "../x.html": "x"})
    assert site_upload.main([str(bad), str(tmp_path / "bad"), "Bad"]) == 1
    assert "points outside the site" in capsys.readouterr().err
    assert not (tmp_path / "bad").exists()

    (tmp_path / "notzip.zip").write_text("hello")
    assert site_upload.main([str(tmp_path / "notzip.zip"), str(tmp_path / "nz")]) == 1
    assert "isn't a zip archive" in capsys.readouterr().err

    # A folder that's already there is someone else's: refused and left alone.
    assert site_upload.main([str(good), str(tmp_path / "good")]) == 1
    assert (tmp_path / "good" / "index.html").is_file()
