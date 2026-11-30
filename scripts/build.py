"""Builds the clients pages from clients.json.

Run from the repo root:  python3 scripts/build.py

Writes:
  public/work/index.html          the clients page
  public/work/<slug>/index.html   one landing page per client
  the featured block on public/index.html (first 3 clients)

Photos (optional, any missing photo shows a labeled placeholder):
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


def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" type="image/png" href="/assets/h-mark-black.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">skip_to_content()</a>

<header class="nav" id="top">
  <div class="wrap">
    <a class="logo" href="/" aria-label="Hush Hush home">&gt;&gt;&gt; hush hush_</a>
    <button class="btn menu-btn" aria-expanded="false" aria-controls="nav-links">menu()</button>
    <nav class="nav-links" id="nav-links" aria-label="Main">
      <a href="/work/" aria-current="page">work()</a>
      <a href="/#services">services()</a>
      <a href="/#faq">faq()</a>
      <a href="/#contact">say_hi()</a>
    </nav>
  </div>
</header>
"""


FOOT = """
<footer>
  <div class="wrap">
    <span>&copy; 2026 hush hush ltd. &middot; longmont, colorado</span>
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
        <a class="btn" href="/#services">see_the_tiers()</a>
      </div>
    </div>
  </section>
</main>
"""


def frame(file, alt, tag="div"):
    return (f'<{tag} class="frame"><img src="/assets/work/{file}" alt="{e(alt)}" loading="lazy" '
            f'onload="this.nextElementSibling.remove()" onerror="this.remove()"><div class="ph" aria-hidden="true">add photo:<br>assets/work/{file}</div></{tag}>')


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

work = head("work | hush hush_", "Local businesses Hush Hush runs social media, content and email for.") + f"""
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
    page = head(f"{c['name']} | hush hush_", f"{c['name']}: {c['what']}") + f"""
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
print(f"built {len(clients)} client pages")
