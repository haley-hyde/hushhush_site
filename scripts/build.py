"""Builds the clients pages from clients.json.

Run from the repo root:  python3 scripts/build.py

Writes:
  public/work/index.html          the clients page
  public/work/<slug>/index.html   one landing page per client
  the featured block on public/index.html (first 3 clients)
  the SEO tags and nav on public/index.html and public/services/index.html
  public/sitemap.xml

Photos (a missing photo shows a "photo coming soon" box):
  public/assets/work/<slug>.jpg        main photo (cards and page hero)
  public/assets/work/<slug>-1.jpg ..3  gallery on the client page
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
clients = json.loads((ROOT / "clients.json").read_text())
e = html.escape


SITE = "https://hushhush.ltd"
OG_DEFAULT = SITE + "/assets/og.png"


def seo(title, desc, path, image=OG_DEFAULT, kind="website"):
    url = SITE + path
    return f"""<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Hush Hush Ltd.">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{image}">"""


def nav(current):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="nav" id="top">
  <div class="wrap">
    <a class="logo" href="/" aria-label="Hush Hush home">&gt;&gt;&gt; hush hush_</a>
    <button class="btn menu-btn" aria-expanded="false" aria-controls="nav-links">menu()</button>
    <nav class="nav-links" id="nav-links" aria-label="Main">
      {a("/work/", "work()", "work")}
      {a("/services/", "services()", "services")}
      {a("/services/#faq", "faq()", "faq")}
      {a("#contact", "say_hi()", "contact")}
    </nav>
  </div>
</header>"""


def head(title, desc, path, image=OG_DEFAULT, current="work"):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{seo(title, desc, path, image)}
<link rel="icon" type="image/png" href="/assets/h-mark-black.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">skip_to_content()</a>

{nav(current)}
"""


FOOT = """
<footer>
  <div class="wrap">
    <span>&copy; 2026 hush hush ltd. &middot; social media management &middot; longmont, colorado</span>
    <span><a href="mailto:haley@hushhush.ltd">haley@hushhush.ltd</a> &middot; <a href="#top">back_to_top()</a></span>
  </div>
</footer>

<script src="/main.js"></script>
</body>
</html>
"""


def contact(heading):
    return f"""
  <section id="contact" class="contact" aria-labelledby="contact-h">
    <div class="wrap">
      <span class="comment">say hi</span>
      <h2 id="contact-h">{e(heading)}_</h2>
      <p class="lede">Tell me what you're currently doing, what's getting neglected, and what you'd like off your plate.</p>
      <div class="row">
        <a class="btn btn-primary" href="mailto:haley@hushhush.ltd?subject=Hush%20Hush%3A%20let%27s%20talk">email_haley()</a>
        <a class="btn" href="/services/">see_the_tiers()</a>
      </div>
    </div>
  </section>
</main>
"""


def frame(file, alt, tag="div"):
    if (PUB / "assets" / "work" / file).exists():
        return f'<{tag} class="frame"><img src="/assets/work/{file}" alt="{e(alt)}" loading="lazy"></{tag}>'
    return f'<{tag} class="frame"><div class="ph" aria-hidden="true">photo coming soon</div></{tag}>'


def handle(c):
    if not c.get("instagram"):
        return ""
    hd = e(c["instagram"].lstrip("@"))
    return f'<a class="handle" href="https://instagram.com/{hd}" rel="noopener" aria-label="{e(c["name"])} on Instagram">@{hd}</a>'


def kind_line(c):
    return c["kind"] + (f" · {c['place']}" if c["place"] else "")


# clients page
cards = []
for i, c in enumerate(clients, 1):
    lis = "".join(f"<li>{e(x)}</li>" for x in c["items"])
    cards.append(f"""        <article class="client">
          <a class="photo" href="/work/{c['slug']}/" aria-label="{e(c['name'])}">
            {frame(c['slug'] + '.jpg', c['name'] + ' work')}
          </a>
          <div class="client-meta"><span class="num">{i:02d}</span><h2><a href="/work/{c['slug']}/">{e(c['name'])}</a></h2></div>
          <span class="comment">{e(kind_line(c))}</span>
          {handle(c)}
          <p class="what">{e(c['what'])}</p>
          <ul class="indent">{lis}</ul>
          <a class="btn more-btn" href="/work/{c['slug']}/">view_project()</a>
        </article>""")

work = head("Client Work | Hush Hush, Social Media in Longmont, CO", "Local Longmont and Front Range businesses Hush Hush runs social media, content and email for: restaurants, shops, a skin clinic and a local podcast.", "/work/") + f"""
<main id="main">
  <div class="page-hero">
    <div class="wrap">
      <span class="comment">the work</span>
      <h1><span class="gt" aria-hidden="true">&gt;&gt;&gt;</span>clients<span class="cursor" aria-hidden="true">_</span></h1>
      <p class="lede">Local businesses we post, plan and write for. Hover, tap or scroll to bring each one into color.</p>
    </div>
  </div>

  <section aria-label="Client work">
    <div class="wrap">
      <div class="clients">
{chr(10).join(cards)}
      </div>
    </div>
  </section>
""" + contact("your business could be next") + FOOT
(PUB / "work").mkdir(exist_ok=True)
(PUB / "work" / "index.html").write_text(work)

# one page per client
for i, c in enumerate(clients):
    nxt = clients[(i + 1) % len(clients)]
    lis = "".join(f"<li>{e(x)}</li>" for x in c["items"])
    gallery = "\n".join(
        f'          <figure class="photo">{frame(c["slug"] + f"-{n}.jpg", c["name"] + f" photo {n}")}</figure>'
        for n in (1, 2, 3))
    quote = ""
    if c.get("quote"):
        quote = f"""
  <section class="proof" aria-label="Client words">
    <div class="wrap">
      <span class="comment">client words</span>
      <h2>"{e(c['quote'])}"</h2>
      <p>{e(c.get('quote_by', ''))}</p>
    </div>
  </section>
"""
    ig = ""  # the instagram handle is shown under the client name instead
    title = f"{c.get('display', c['name'].title())} | Client Work by Hush Hush, Longmont CO"
    page = head(title, f"{c.get('display', c['name'].title())}: {c['what']} Social media and content by Hush Hush in Longmont, Colorado.", f"/work/{c['slug']}/", f"{SITE}/assets/work/{c['slug']}.jpg") + f"""
<main id="main">
  <div class="page-hero">
    <div class="wrap">
      <a class="comment back" href="/work/">all clients</a>
      <h1><span class="gt" aria-hidden="true">&gt;&gt;&gt;</span>{e(c['name'])}<span class="cursor" aria-hidden="true">_</span></h1>
      <span class="comment">{e(kind_line(c))}</span>
      {handle(c)}
      <p class="lede">{e(c['what'])}</p>
    </div>
  </div>

  <section aria-labelledby="about-h" class="first">
    <div class="wrap split">
      <figure class="photo hero-photo">{frame(c['slug'] + '.jpg', c['name'] + ' work')}</figure>
      <div>
        <div class="head"><span class="num">01</span><h2 id="about-h">the project</h2></div>
        <p class="intro">{e(c['story'])}</p>
        <div class="head"><span class="num">02</span><h2>what we do</h2></div>
        <ul class="indent big">{lis}</ul>
        <div class="row more">{ig}
          <a class="btn btn-primary" href="/#contact">start_a_conversation()</a>
        </div>
      </div>
    </div>
  </section>

  <section aria-label="Gallery">
    <div class="wrap">
      <div class="head"><span class="num">03</span><h2>a closer look</h2></div>
      <div class="work-grid">
{gallery}
      </div>
    </div>
  </section>
{quote}
  <section aria-label="Next client">
    <div class="wrap next">
      <span class="comment">next client</span>
      <a class="next-link" href="/work/{nxt['slug']}/">{e(nxt['name'])} &rarr;</a>
    </div>
  </section>
""" + contact("want this for your business") + FOOT
    d = PUB / "work" / c["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page)

# homepage featured block (first 3)
feat = "\n".join(f"""        <a class="photo" href="/work/{c['slug']}/">
          {frame(c['slug'] + '.jpg', c['name'] + ' work')}
          <figcaption class="comment">{e(c['name'])}, {e(c['kind'])}</figcaption>
        </a>""" for c in clients[:3])
home_p = PUB / "index.html"
home = home_p.read_text()
home = re.sub(r"(<!-- featured:start -->\n).*?(\n\s*<!-- featured:end -->)",
              lambda m: m.group(1) + feat + m.group(2), home, flags=re.S)
home_p.write_text(home)

# shared SEO block + nav on hand-written pages
PAGES = {
    "index.html": ("Hush Hush | Social Media Management in Longmont, CO",
                   "Hush Hush Ltd. is a small studio in Longmont, Colorado running social media for local businesses: scheduling, content, captions and community, priced in three clear tiers.",
                   "/", "home"),
    "services/index.html": ("Social Media Management Services & Pricing | Longmont, CO | Hush Hush",
                            "Social media management in Longmont, Colorado in three tiers: Coordination from $425/mo, Shaping $900/mo, Partnership from $1,500/mo. What's included, what you provide, and FAQ.",
                            "/services/", "services"),
}
for rel, (t, d, path, cur) in PAGES.items():
    f = PUB / rel
    if not f.exists():
        continue
    s = f.read_text()
    s = re.sub(r"<!-- seo:start -->.*?<!-- seo:end -->", lambda m: "<!-- seo:start -->\n" + seo(t, d, path) + "\n<!-- seo:end -->", s, flags=re.S)
    s = re.sub(r"<!-- nav:start -->.*?<!-- nav:end -->", lambda m: "<!-- nav:start -->\n" + nav(cur) + "\n<!-- nav:end -->", s, flags=re.S)
    f.write_text(s)

# sitemap
urls = ["/", "/services/", "/work/"] + [f"/work/{c['slug']}/" for c in clients]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    pr = "1.0" if u == "/" else "0.8" if u in ("/services/", "/work/") else "0.6"
    sm.append(f"  <url><loc>{SITE}{u}</loc><priority>{pr}</priority></url>")
sm.append("</urlset>")
(PUB / "sitemap.xml").write_text("\n".join(sm) + "\n")
print(f"built {len(clients)} client pages, sitemap with {len(urls)} urls")
