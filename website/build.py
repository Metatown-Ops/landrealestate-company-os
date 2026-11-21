"""Generate the company website into the deployment allowlist."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import shutil
import sys
from urllib.parse import urlsplit
from xml.sax.saxutils import escape as xml_escape

sys.path.insert(0, str(Path(__file__).parent))
from content import SERVICES, PROJECTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tmp" / "public-site"
BASE_URL = "https://landrealestate-design.netlify.app"
PAGES = {}

def button(text, href, secondary=False):
    css = "button secondary" if secondary else "button"
    return f'<a class="{css}" href="{escape(href)}">{escape(text)}</a>'

def eyebrow(text):
    return f'<span class="eyebrow">{escape(text)}</span>'

def picture(filename, alt, eager=False):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="/brand-assets/{filename}" alt="{escape(alt)}" {loading} width="1500" height="844">'

def service_url(slug):
    return "/services/" + slug + "/"

def contact_url(slug="general"):
    return "/contact/?service=" + slug

def logo():
    return '<a class="logo" href="/" aria-label="LandRealestate home"><img src="/brand-assets/landrealestate-logo-v1.png" width="2172" height="724" alt="LandRealestate"></a>'

def navigation(path):
    items = [("/#services", "Services"), ("/projects/", "Projects"), ("/about/", "About"), ("/contact/", "Contact")]
    def links():
        result = []
        for href, label in items:
            current = ' aria-current="page"' if path == href else ""
            result.append(f'<a href="{href}"{current}>{label}</a>')
        return "".join(result)
    return f'''<header class="site-head"><div class="wrap nav">{logo()}
    <nav class="desktop-nav" aria-label="Main navigation">{links()}{button("Discuss your project", "/contact/")}</nav>
    <details class="menu"><summary>Menu</summary><nav class="mobile-nav" aria-label="Mobile navigation">{links()}</nav></details>
    </div></header>'''

def footer():
    services = "".join(f'<a href="{service_url(slug)}">{item["name"]}</a>' for slug, item in SERVICES.items())
    return f'''<footer><div class="wrap"><div class="footer-grid">
    <div>{logo()}<address>440 Collins Street<br>Melbourne, Australia</address></div>
    <nav class="footer-links" aria-label="Footer services"><strong>What we do</strong>{services}</nav>
    <nav class="footer-links" aria-label="Footer company"><strong>LandRealestate</strong><a href="/about/">About us</a><a href="/projects/">Project preparation</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a></nav>
    </div><div class="footer-bottom"><span>© 2026 LandRealestate</span><span>Property. Place. Possibility.</span></div></div></footer>'''

def cta(title="Let's talk about your next step.", text="Bring your location, your priorities and the questions that matter.", slug="general"):
    return f'<section class="section contact-band"><div><h2>{title}</h2><p>{text}</p></div>{button("Prepare your project brief",contact_url(slug))}</section>'

def cards():
    result = []
    for slug, item in SERVICES.items():
        result.append(f'''<article class="card">{eyebrow(item["short"])}<h3>{item["name"]}</h3><p>{item["description"]}</p><a class="text-link" href="{service_url(slug)}">Explore {item["short"].lower()}</a></article>''')
    return '<div class="cards">' + "".join(result) + "</div>"

def page_head(label, title, intro):
    return f'<header class="page-head">{eyebrow(label)}<h1>{title}</h1><p class="intro">{intro}</p></header>'

def render(path, title, description, body, noindex=False):
    canonical = BASE_URL + path
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    PAGES[path] = f'''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | LandRealestate</title><meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}"><meta property="og:title" content="{escape(title)} | LandRealestate">
<meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}/brand-assets/landscape.webp">{robots}
<link rel="stylesheet" href="/assets/styles.css"><script src="/assets/site.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>{navigation(path)}
<main id="main" class="wrap" tabindex="-1">{body}</main>{footer()}</body></html>'''

service_links = "".join(f'<a href="{service_url(slug)}">{item["name"]}<span aria-hidden="true">＋</span></a>' for slug, item in SERVICES.items())
home = f'''<section class="home-hero" aria-labelledby="home-title">
<div class="hero-heading"><h1 id="home-title">A place for your<br>next chapter.</h1><p>Property development, real estate agency and commercial fit-outs.<br>LandRealestate, Melbourne.</p></div>
<div class="hero-visual"><figure class="hero-photo">{picture("commercial-interior.webp","Daylit interior with timber joinery and a pale stone counter",True)}</figure>
<aside class="hero-info"><div>{eyebrow("LandRealestate")}<h2>Property.<br>Place.<br>Possibility.</h2><p>Explore our three areas of business and find the right starting point.</p></div>
<div class="service-list">{service_links}</div>{button("Discover LandRealestate","/about/",True)}</aside></div>
<div class="hero-strip"><div><strong>Start with what matters to you.</strong><p>Your space, your location, your next move.</p></div>{button("Prepare your project brief","/contact/")}</div>
</section>
<section class="section" id="services"><header class="section-heading"><h2>Three perspectives.<br>One place to start.</h2><p>From property and land to commercial spaces, explore the business area that fits your next step.</p></header>{cards()}</section>
<section class="section feature"><figure class="feature-photo">{picture("landscape.webp","Open countryside with a road following the landscape")}</figure><div class="feature-copy">{eyebrow("Before the first conversation")}<h2>A clearer brief.<br>A better starting point.</h2><p>Gather the location, your objectives and the information you already have. Our project preparation guides help you organise the questions for your next conversation.</p>{button("Explore project guides","/projects/",True)}</div></section>
<section class="section split"><div>{eyebrow("About LandRealestate")}<h2>Based in Melbourne.<br>Looking ahead.</h2></div><div><p>Established in 2022, LandRealestate operates across property development, real estate agency and commercial fit-outs. Our office is at 440 Collins Street, Melbourne.</p><div class="fact-row"><div><strong>2022</strong><span>Established</span></div><div><strong>Melbourne</strong><span>Our home</span></div></div><a class="text-link" href="/about/">Meet the company</a></div></section>
{cta()}'''
render("/", "Property development, real estate & commercial fit-outs", "LandRealestate is a Melbourne company working across property development, real estate agency and commercial fit-outs. Established in 2022.", home)

for slug, item in SERVICES.items():
    questions = "".join(f'<article class="card soft"><h3>{heading}</h3><p>{text}</p></article>' for heading, text in item["questions"])
    checklist = "".join(f'<li>{text}</li>' for text in item["materials"])
    body = f'''<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">{item["name"]}</span></nav>
    <section class="service-hero"><div class="copy">{eyebrow(item["name"])}<h1>{item["headline"]}</h1><p>{item["intro"]}</p>{button("Prepare your brief", contact_url(slug))}</div><figure>{picture(item["image"],item["alt"],True)}</figure></section>
    <section class="section split"><div>{eyebrow("A considered starting point")}<h2>{item["description"]}</h2></div><div><p>{item["context"]}</p></div></section>
    <section class="section"><header class="section-heading"><h2>Begin with the essentials.</h2><p>Use these three areas to organise your project information.</p></header><div class="cards">{questions}</div></section>
    <section class="section split"><div>{eyebrow("Bring to the conversation")}<h2>What to have<br>at hand.</h2></div><ul class="checklist">{checklist}</ul></section>
    {cta("Put your ideas into words.","Prepare a concise summary of your requirements to keep and share.",slug)}'''
    render(service_url(slug), item["name"], item["intro"], body)

guide_cards = []
for slug, item in SERVICES.items():
    checklist = "".join(f'<li>{escape(text)}</li>' for text in item["materials"])
    guide_cards.append(f'<article class="card soft">{eyebrow(item["name"])}<h3>{item["brief"]}</h3><ul class="checklist">{checklist}</ul><a class="text-link" href="{contact_url(slug)}">Create your brief</a></article>')
projects_body = page_head("Project preparation", "Good projects begin<br>with good questions.", "Choose your area of interest and gather the information that makes a first conversation more useful.")
projects_body += '<section class="section" style="margin-top:16px"><div class="cards">' + "".join(guide_cards) + '</div></section>'
# Approved projects are rendered from the same public record for list and detail.
for project in PROJECTS:
    required = ("slug", "name", "location", "role", "summary", "body")
    assert all(project.get(key) for key in required), "Incomplete public project"
    assert project.get("approved") is True, "Project is not approved for publication"
    path = "/projects/" + project["slug"] + "/"
    projects_body += f'<article class="section card"><h2>{escape(project["name"])}</h2><p>{escape(project["location"])}</p><p>{escape(project["summary"])}</p>{button("View project",path)}</article>'
    detail = page_head(project["location"], escape(project["name"]), escape(project["summary"]))
    detail += '<section class="reading"><h2>Our role</h2><p>' + escape(project["role"]) + '</p>'
    for heading, paragraph in project["body"]:
        detail += f'<h2>{escape(heading)}</h2><p>{escape(paragraph)}</p>'
    detail += "</section>" + cta()
    render(path, project["name"], project["summary"], detail)
render("/projects/","Project preparation", "Prepare a development, property or commercial fit-out brief with LandRealestate's project guides.", projects_body + cta())

about = page_head("About us", "LandRealestate.<br>At home in Melbourne.", "Property development, real estate agency and commercial fit-outs. Three areas of business, brought together under one name.")
about += f'''<section class="feature"><figure class="feature-photo">{picture("commercial-interior.webp","Sunlit space with oak finishes and stone detailing",True)}</figure><div class="feature-copy">{eyebrow("Our company")}<h2>A foundation<br>for the next chapter.</h2><p>LandRealestate was established in 2022. Based at 440 Collins Street in Melbourne, our business spans property development, real estate agency and commercial fit-outs.</p><div class="fact-row"><div><strong>2022</strong><span>Established</span></div><div><strong>Melbourne</strong><span>Based here</span></div></div></div></section>
<section class="section"><header class="section-heading"><h2>Explore our business.</h2></header>{cards()}</section>{cta()}'''
render("/about/","About LandRealestate","Established in 2022, LandRealestate is based at 440 Collins Street, Melbourne, and operates in property development, real estate agency and commercial fit-outs.",about)

options = '<option value="general">General enquiry</option>' + "".join(f'<option value="{slug}">{item["name"]}</option>' for slug,item in SERVICES.items())
contact = page_head("Your next step", "Make room for<br>your next idea.", "Organise your requirements into a clear project brief, ready to keep and share.")
contact += f'''<section class="contact-grid"><aside class="address-panel">{eyebrow("Our office")}<h2>Melbourne</h2><address>440 Collins Street<br>Melbourne, Australia</address><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=440+Collins+Street+Melbourne" target="_blank" rel="noopener noreferrer">View location</a></aside>
<div class="form-panel"><h2>Prepare your project brief.</h2><p>Create a summary of your needs and download it to your device. Your details stay in this page until you leave or refresh. This form does not send an enquiry.</p>
<form id="project-brief" novalidate><div class="form-grid">
<div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required maxlength="120" aria-describedby="name-error"><span id="name-error" class="error"></span></div>
<div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="254" aria-describedby="email-error"><span id="email-error" class="error"></span></div>
<div class="field"><label for="phone">Phone <span class="optional">(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" maxlength="40"></div>
<div class="field"><label for="service">Area of interest</label><select id="service" name="service">{options}</select></div>
<div class="field full"><label for="location">Project location <span class="optional">(optional)</span></label><input id="location" name="location" maxlength="240" autocomplete="street-address"></div>
<div class="field full"><label for="message">Project overview</label><textarea id="message" name="message" required maxlength="6000" aria-describedby="message-help message-error"></textarea><span id="message-help" class="optional">Describe your objectives, the space or property, and your preferred timing.</span><span id="message-error" class="error"></span></div>
</div><div class="form-actions"><button class="button" type="submit">Create summary</button><button class="button secondary" type="button" id="download-brief" disabled>Download brief</button></div><p class="status" id="brief-status" role="status"></p><p class="optional">Read how this page handles your details in our <a href="/privacy/">privacy information</a>.</p>
</form><section class="brief-output" id="brief-output" tabindex="-1" aria-labelledby="brief-title" hidden><h3 id="brief-title">Your project brief</h3><pre id="brief-text"></pre></section></div></section>'''
render("/contact/","Contact & project brief","Find LandRealestate at 440 Collins Street, Melbourne. Prepare and download a brief for your development, property or commercial fit-out project.",contact)

privacy = page_head("Privacy", "Your information.", "How this website handles the information you enter.")
privacy += '''<section class="reading"><h2>The project brief tool</h2><p>The brief tool runs in your browser. The name, email, telephone number, location and overview you enter are used to produce a text summary on this page. The tool does not submit this information to LandRealestate or save it in browser storage. Refreshing or leaving the page clears the entered values.</p><h2>Downloaded files</h2><p>If you download a brief, the text file is saved through your browser to your device. You decide where to store it and whom to share it with. Take care when using a shared device.</p><h2>Website hosting</h2><p>This website is hosted on Netlify. Hosting infrastructure processes technical request information to deliver the pages and operate its service. You can read more in <a href="https://www.netlify.com/privacy/" target="_blank" rel="noopener noreferrer">Netlify's privacy statement</a>.</p><h2>External links</h2><p>Following an external link opens a service with its own privacy practices. The location link opens Google Maps. This website does not embed a map or a third-party analytics script.</p><h2>Company location</h2><p>LandRealestate<br>440 Collins Street, Melbourne, Australia</p><p>Last updated 21 November 2026.</p></section>'''
render("/privacy/","Privacy","Information about the LandRealestate website's browser-based project brief tool and hosting.",privacy)
render("/404.html","Page not found","Find your way back to LandRealestate.",page_head("Page not found","Let's get you<br>back on track.","This address is unavailable. Explore our business or return to the homepage.")+button("Back to home","/")+ '<section class="section">'+cards()+'</section>',True)

OUT.mkdir(parents=True,exist_ok=True)
for child in OUT.iterdir():
    if child.is_dir():
        shutil.rmtree(child)
    else:
        child.unlink()
for path, document in PAGES.items():
    destination = OUT / ("404.html" if path == "/404.html" else path.strip("/") + "/index.html" if path != "/" else "index.html")
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(document)
(OUT / "assets").mkdir()
for name in ("styles.css","site.js"):
    shutil.copy2(ROOT / "website" / name, OUT / "assets" / name)
(OUT / "brand-assets").mkdir()
for name in ("landrealestate-logo-v1.png","landscape.webp","commercial-interior.webp"):
    shutil.copy2(ROOT / "company" / "brand-assets" / name,OUT / "brand-assets" / name)
(OUT / "_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+BASE_URL+"/sitemap.xml\n")
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join("<url><loc>"+xml_escape(BASE_URL+path)+"</loc></url>" for path in PAGES if path!="/404.html")+"</urlset>")

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.h1=0

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, "Duplicate id"
            self.ids.add(a["id"])
        if tag=="h1":
            self.h1+=1
        for key in ("src","href"):
            if a.get(key):
                self.links.append(a[key])

for path,document in PAGES.items():
    parser=Links()
    parser.feed(document)
    assert parser.h1==1, path
    for link in parser.links:
        parts=urlsplit(link)
        if parts.scheme:
            continue
        target_path=parts.path or path
        if parts.fragment:
            target=Links()
            target.feed(PAGES.get(target_path,""))
            assert parts.fragment in target.ids, (path,link)
        if target_path in PAGES:
            continue
        assert (OUT / target_path.lstrip("/")).is_file(),(path,link)
assert not (OUT / "design-system.html").exists()
assert not list(OUT.rglob("*.md"))
print(f"Built and checked {len(PAGES)} company website pages.")
