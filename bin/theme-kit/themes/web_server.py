"""The plain web-server page: what a freshly installed Apache on Ubuntu shows
before anyone sets up a site. A new install serves this until it's given a
name. It names nothing, so it needs no site name, and its error pages are the
server's own plain ones (they match the decoy's Server header)."""

import kit

STYLE = """
* { margin: 0; padding: 0; }
body, html { padding: 3px 3px 3px 3px; background-color: #D8DBE2;
  font-family: Ubuntu, Verdana, sans-serif; font-size: 11pt; text-align: center; }
div.main_page { position: relative; display: table; width: 800px; max-width: 100%;
  margin: 20px auto 0 auto; border: 1px solid #A8AFBE; border-top: 0;
  background-color: #FFFFFF; text-align: center; }
div.page_header { height: 72px; width: 100%; background-color: #F5F6F7; border-bottom: 1px solid #A8AFBE; }
div.page_header span { display: block; padding: 22px 16px 0 16px; font-size: 22pt; font-weight: bold; color: #303030; text-align: center; }
div.content_section_text { padding: 4px 8px 4px 8px; color: #000000; font-size: 100%; text-align: left; }
div.content_section_text pre { padding: 8px; margin: 12px 0; font-size: 90%; line-height: 1.4;
  background-color: #F4F4F4; border: 1px solid #DDDDDD; overflow-x: auto; }
div.content_section_text p { margin-bottom: 6px; }
div.content_section_text ul, div.content_section_text li { padding: 4px 8px 4px 16px; }
div.section_header { padding: 3px 6px 3px 6px; margin: 8px 0 4px 0; background-color: #8E9CB2;
  color: #FFFFFF; font-weight: bold; font-size: 112%; text-align: center; }
div.section_header_red { background-color: #CD214F; }
.floating_element { position: relative; float: left; }
tt { font-family: monospace; font-size: 95%; }
"""

PAGE = f"""<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Apache2 Ubuntu Default Page: It works</title>
<style type="text/css" media="screen">{STYLE}</style>
</head>
<body>
<div class="main_page">
  <div class="page_header floating_element"><span>Apache2 Default Page</span></div>

  <div class="content_section floating_element">
    <div class="section_header section_header_red"><div id="about"></div>It works!</div>
    <div class="content_section_text">
      <p>This is the default welcome page, used to test that the Apache2 server works after
      installation on Ubuntu systems. If you can read this page, the web server at this address is
      running, but no website has been set up for it yet.</p>
      <p>If you are this server's administrator, replace this file (found at
      <tt>/var/www/html/index.html</tt>) before going any further.</p>
      <p>If you are a visitor and expected a website here, the site may be undergoing maintenance.
      Please try again later, or contact the site's administrator.</p>
    </div>

    <div class="section_header"><div id="changes"></div>Configuration overview</div>
    <div class="content_section_text">
      <p>Ubuntu's Apache2 configuration is laid out differently from the upstream default: it is
      split into several files, each with one job. The layout is described in
      <tt>/usr/share/doc/apache2/README.Debian.gz</tt>. With the <tt>apache2-doc</tt> package
      installed, the full manual is also served from <tt>/manual</tt> on this server.</p>
      <p>The configuration on an Ubuntu web server looks like this:</p>
<pre>
/etc/apache2/
|-- apache2.conf
|       `--  ports.conf
|-- mods-enabled
|       |-- *.load
|       `-- *.conf
|-- conf-enabled
|       `-- *.conf
|-- sites-enabled
|       `-- *.conf
</pre>
      <ul>
        <li><tt>apache2.conf</tt> is the main configuration file. It pulls in the other files
        when the server starts.</li>
        <li><tt>ports.conf</tt> sets the ports the server listens on. It is always included from
        the main configuration file.</li>
        <li>The <tt>mods-enabled/</tt>, <tt>conf-enabled/</tt> and <tt>sites-enabled/</tt>
        directories hold links to the modules, configuration snippets and virtual hosts that are
        switched on. Their counterparts in the <tt>-available/</tt> directories are switched on
        and off with <tt>a2enmod</tt>, <tt>a2dismod</tt>, <tt>a2ensite</tt>, <tt>a2dissite</tt>,
        <tt>a2enconf</tt> and <tt>a2disconf</tt>.</li>
        <li>Start and stop the server with <tt>systemctl</tt>, for example
        <tt>systemctl restart apache2</tt>, rather than by calling the server binary
        directly.</li>
      </ul>
    </div>

    <div class="section_header"><div id="docroot"></div>Document roots</div>
    <div class="content_section_text">
      <p>By default, Ubuntu only lets the server reach files under <tt>/var/www</tt>, users'
      <tt>public_html</tt> directories (when switched on) and <tt>/usr/share</tt> (for web
      applications). To serve files from anywhere else, allow that directory in
      <tt>/etc/apache2/apache2.conf</tt>.</p>
      <p>The default document root is <tt>/var/www/html</tt>. Add your own virtual hosts under
      <tt>/etc/apache2/sites-available/</tt>.</p>
    </div>

    <div class="section_header"><div id="bugs"></div>Reporting problems</div>
    <div class="content_section_text">
      <p>Report problems with the Apache2 package using Ubuntu's <tt>ubuntu-bug</tt> tool. Please
      check the existing bug reports for the package before filing a new one.</p>
      <p>Problems with a website on this server are best reported to the people who run it.</p>
    </div>
  </div>
</div>
</body>
</html>
"""

# Apache's own error pages, as the server sends them with no site set up.
NOT_FOUND = """<!DOCTYPE HTML PUBLIC "-//IETF//DTD HTML 2.0//EN">
<html><head>
<title>404 Not Found</title>
</head><body>
<h1>Not Found</h1>
<p>The requested URL was not found on this server.</p>
</body></html>
"""

UNAVAILABLE = """<!DOCTYPE HTML PUBLIC "-//IETF//DTD HTML 2.0//EN">
<html><head>
<title>503 Service Unavailable</title>
</head><body>
<h1>Service Unavailable</h1>
<p>The server is temporarily unable to service your
request due to maintenance downtime or capacity
problems. Please try again later.</p>
</body></html>
"""


def build():
    site = kit.Site(
        slug="web-server",
        name="Web server",
        description="A freshly installed web server's \"It works!\" page, with no site set up. Needs no name.",
        named=False,
    )
    site.page(["/", "/index.html"], "index.html", PAGE)
    site.file("404.html", NOT_FOUND)
    site.file("503.html", UNAVAILABLE)
    return site
