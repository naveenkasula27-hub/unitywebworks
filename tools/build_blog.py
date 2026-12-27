#!/usr/bin/env python3
"""Generate blog.html and every blog post page for unitywebworks.com.

Content lives in tools/blog_posts.py. Run from the repo root:

    python tools/build_blog.py

It rewrites blog.html and one HTML file per post. Nothing else is touched.
The shared header/footer come from tools/_shell-nav.html and
tools/_shell-footer.html, which were lifted from service-web-design.html so
every page on the site carries the same chrome.
"""

from __future__ import annotations

import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from blog_posts import POSTS, CATEGORIES, AUTHOR, SITE  # noqa: E402

NAV = open(os.path.join(HERE, "_shell-nav.html"), encoding="utf-8").read()
FOOTER = open(os.path.join(HERE, "_shell-footer.html"), encoding="utf-8").read()

GTAG = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZQ8E1VCLYS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-ZQ8E1VCLYS');
</script>"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Poppins:wght@400;500;700&family=JetBrains+Mono:wght@400;500;700&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Poppins:wght@400;500;700&family=JetBrains+Mono:wght@400;500;700&display=swap"></noscript>"""


def e(text: str) -> str:
    return html.escape(text, quote=True)


def head(*, title, description, url, image, extra="") -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#14213D">
<title>{e(title)}</title>
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="images/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="UnityWebWorks">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="UnityWebWorks blog" href="{SITE}/blog-feed.xml">
<link rel="stylesheet" href="styles.css">
{FONTS}
{extra}{GTAG}
</head>
<body>
{NAV}
"""


def slug_id(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "section"


def toc_and_body(body_html: str):
    """Add ids to every <h2> in the body and build the matching TOC."""
    items = []

    def repl(m):
        inner = m.group(1)
        plain = re.sub(r"<[^>]+>", "", inner).strip()
        hid = slug_id(plain)
        items.append((hid, plain))
        return f'<h2 id="{hid}">{inner}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", repl, body_html, flags=re.S)
    if not items:
        return body, ""
    links = "\n".join(
        f'      <li><a href="#{hid}">{e(text)}</a></li>' for hid, text in items
    )
    toc = f"""<aside class="post-toc" aria-label="On this page">
    <h2>On this page</h2>
    <ol>
{links}
    </ol>
  </aside>"""
    return body, toc


def faq_html(faqs):
    if not faqs:
        return ""
    blocks = "\n".join(
        f"""    <details>
      <summary>{e(q)}</summary>
      <p>{a}</p>
    </details>"""
        for q, a in faqs
    )
    return f"""
  <section class="post-faq reveal" aria-labelledby="faq-title">
    <h2 id="faq-title">Common questions</h2>
{blocks}
  </section>
"""


def faq_schema(faqs):
    if not faqs:
        return ""
    import json

    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": re.sub(r"<[^>]+>", "", a),
                },
            }
            for q, a in faqs
        ],
    }
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(data, indent=2, ensure_ascii=False)
        + "\n</script>\n"
    )


def article_schema(p):
    import json

    data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p["title"],
        "description": p["description"],
        "image": f"{SITE}/{p['image']}",
        "datePublished": p["date"],
        "dateModified": p.get("updated", p["date"]),
        "inLanguage": "en-IN",
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": f"{SITE}/{p['slug']}.html",
        },
        "author": {
            "@type": "Person",
            "name": AUTHOR["name"],
            "jobTitle": AUTHOR["role"],
            "url": AUTHOR["url"],
            "sameAs": AUTHOR["same_as"],
        },
        "publisher": {
            "@type": "Organization",
            "name": "UnityWebWorks",
            "url": SITE,
            "logo": {
                "@type": "ImageObject",
                "url": f"{SITE}/images/logo.png",
            },
        },
    }
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(data, indent=2, ensure_ascii=False)
        + "\n</script>\n"
    )


def breadcrumb_schema(p):
    import json

    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog.html"},
            {"@type": "ListItem", "position": 3, "name": p["title"]},
        ],
    }
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(data, indent=2, ensure_ascii=False)
        + "\n</script>\n"
    )


def pretty_date(iso: str) -> str:
    from datetime import date

    y, m, d = (int(x) for x in iso.split("-"))
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    return f"{date(y, m, d).day} {months[m - 1]} {y}"


def author_box() -> str:
    links = "\n".join(
        f'        <a href="{url}" target="_blank" rel="noopener">{e(label)}</a>'
        for label, url in AUTHOR["links"]
    )
    return f"""
  <section class="author-box reveal" aria-label="About the author">
    <span class="author-avatar" aria-hidden="true">NK</span>
    <div>
      <h2>{e(AUTHOR['name'])}</h2>
      <p class="author-role">{e(AUTHOR['role'])}</p>
      <p>{AUTHOR['bio']}</p>
      <div class="author-links">
{links}
      </div>
    </div>
  </section>
"""


def related_html(p, by_slug):
    rel = [by_slug[s] for s in p.get("related", []) if s in by_slug]
    if not rel:
        return ""
    cards = "\n".join(
        f"""      <a class="related-card" href="{r['slug']}.html">
        <span class="blog-tag">{e(CATEGORIES[r['category']])}</span>
        <strong>{e(r['title'])}</strong>
        <span>{e(r['description'])}</span>
      </a>"""
        for r in rel
    )
    return f"""
  <section class="related-posts reveal" aria-labelledby="related-title">
    <span class="eyebrow">Read next</span>
    <h2 id="related-title">More guides</h2>
    <div class="related-grid">
{cards}
    </div>
  </section>
"""


def cta_html(p):
    cta = p.get("cta")
    if not cta:
        return ""
    rows = []
    for label, url, cls in cta["buttons"]:
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        rows.append(f'      <a href="{url}"{ext} class="btn {cls}">{e(label)}</a>')
    buttons = "\n".join(rows)
    return f"""<div class="post-cta">
    <p>{e(cta['title'])}</p>
    <p>{e(cta['text'])}</p>
    <div class="post-cta-btns">
{buttons}
    </div>
  </div>"""


TOC_SCRIPT = """<script>
(function () {
  var links = document.querySelectorAll('.post-toc a[href^="#"]');
  if (!links.length || !('IntersectionObserver' in window)) return;
  var map = {};
  var targets = [];
  links.forEach(function (a) {
    var el = document.getElementById(a.getAttribute('href').slice(1));
    if (el) { map[el.id] = a; targets.push(el); }
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      links.forEach(function (a) { a.classList.remove('is-current'); });
      if (map[en.target.id]) map[en.target.id].classList.add('is-current');
    });
  }, { rootMargin: '-96px 0px -70% 0px', threshold: 0 });
  targets.forEach(function (t) { io.observe(t); });
})();
</script>"""


def build_post(p, by_slug):
    url = f"{SITE}/{p['slug']}.html"
    body, toc = toc_and_body(p["body"])
    body = body.replace("{{CTA}}", cta_html(p))
    extra = article_schema(p) + breadcrumb_schema(p) + faq_schema(p.get("faqs"))
    updated = p.get("updated")
    meta_bits = [
        f'<span>{e(CATEGORIES[p["category"]])}</span>',
        f'<span>By {e(AUTHOR["name"])}</span>',
        f'<span><time datetime="{p["date"]}">{pretty_date(p["date"])}</time></span>',
    ]
    if updated and updated != p["date"]:
        meta_bits.append(
            f'<span>Updated <time datetime="{updated}">{pretty_date(updated)}</time></span>'
        )
    meta_bits.append(f'<span>{p["read"]} min read</span>')

    figure = ""
    if p.get("image"):
        figure = f"""
    <figure class="post-figure reveal">
      <img src="{p['image']}" alt="{e(p['image_alt'])}" width="1200" height="675" decoding="async">
      {f'<figcaption>{e(p["image_caption"])}</figcaption>' if p.get("image_caption") else ''}
    </figure>"""

    out = head(
        title=p["seo_title"],
        description=p["description"],
        url=url,
        image=f"{SITE}/{p['image']}",
        extra=extra,
    )
    out += f"""
<section>
  <nav class="blog-crumbs" aria-label="Breadcrumb">
    <a href="index.html">Home</a><span aria-hidden="true">/</span>
    <a href="blog.html">Blog</a><span aria-hidden="true">/</span>
    <span aria-current="page">{e(p['title'])}</span>
  </nav>

  <div class="post-layout">
    <article>
      <header class="post-head reveal">
        <span class="blog-tag">{e(CATEGORIES[p['category']])}</span>
        <h1>{e(p['title'])}</h1>
        <p class="post-lede">{e(p['lede'])}</p>
        <div class="post-meta">{''.join(meta_bits)}</div>
      </header>
{figure}
      <div class="post-body reveal">
{body}
      </div>
{author_box()}{faq_html(p.get('faqs'))}{related_html(p, by_slug)}
    </article>
{toc}
  </div>
</section>

{FOOTER}
{TOC_SCRIPT}
</body>
</html>
"""
    path = os.path.join(ROOT, f"{p['slug']}.html")
    open(path, "w", encoding="utf-8").write(out)
    return path


def build_index(posts):
    url = f"{SITE}/blog.html"
    used = []
    for key in CATEGORIES:
        if any(p["category"] == key for p in posts):
            used.append(key)
    filters = '\n      <button type="button" class="blog-filter" data-cat="all" aria-pressed="true">All guides</button>\n'
    filters += "\n".join(
        f'      <button type="button" class="blog-filter" data-cat="{k}" aria-pressed="false">{e(CATEGORIES[k])}</button>'
        for k in used
    )

    cards = []
    for p in posts:
        cards.append(
            f"""    <article class="post-card reveal" data-cat="{p['category']}">
      <a class="post-card-media" href="{p['slug']}.html" tabindex="-1" aria-hidden="true">
        <img src="{p['image']}" alt="" width="1200" height="675" loading="lazy" decoding="async">
      </a>
      <div class="post-card-body">
        <span class="blog-tag">{e(CATEGORIES[p['category']])}</span>
        <h3><a href="{p['slug']}.html">{e(p['title'])}</a></h3>
        <p>{e(p['description'])}</p>
        <div class="post-card-meta">
          <span><time datetime="{p['date']}">{pretty_date(p['date'])}</time></span>
          <span>{p['read']} min read</span>
        </div>
      </div>
    </article>"""
        )

    import json

    listing = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "UnityWebWorks blog",
        "url": url,
        "description": "Guides on websites, WhatsApp automation, Google Ads and SEO for businesses in Hyderabad and across India.",
        "blogPost": [
            {
                "@type": "BlogPosting",
                "headline": p["title"],
                "url": f"{SITE}/{p['slug']}.html",
                "datePublished": p["date"],
                "author": {"@type": "Person", "name": AUTHOR["name"]},
            }
            for p in posts
        ],
    }
    extra = (
        '<script type="application/ld+json">\n'
        + json.dumps(listing, indent=2, ensure_ascii=False)
        + "\n</script>\n"
    )

    out = head(
        title="Blog — websites, WhatsApp automation and Google Ads | UnityWebWorks",
        description="Practical guides on websites, WhatsApp automation, Google Ads and SEO, written by the developer who builds them. Hyderabad-based, for businesses across India.",
        url=url,
        image=f"{SITE}/images/og-cover.jpg",
        extra=extra,
    )
    out += f"""
<section class="blog-hero">
  <nav class="blog-crumbs" aria-label="Breadcrumb">
    <a href="index.html">Home</a><span aria-hidden="true">/</span>
    <span aria-current="page">Blog</span>
  </nav>
  <span class="eyebrow">UnityWebWorks blog</span>
  <h1>What I learn building this stuff, written down.</h1>
  <p class="blog-hero-lede">Websites, WhatsApp automation, Google Ads and SEO — what things cost, what works, and what I would do differently. No fluff, no agency sales pitch. Written by the person who writes the code.</p>
</section>

<section aria-labelledby="posts-title" style="padding-block-start:0">
  <h2 id="posts-title" class="eyebrow">Latest guides</h2>
  <div class="blog-filters" role="group" aria-label="Filter guides by topic">
{filters}
  </div>
  <div class="blog-grid" id="blog-grid">
{chr(10).join(cards)}
  </div>
  <p class="blog-empty" id="blog-empty" hidden>No guides in that topic yet. <a href="blog.html">Show all guides</a>.</p>
</section>

{FOOTER}
<script>
(function () {{
  var buttons = document.querySelectorAll('.blog-filter');
  var cards = document.querySelectorAll('.post-card');
  var empty = document.getElementById('blog-empty');
  if (!buttons.length) return;
  buttons.forEach(function (b) {{
    b.addEventListener('click', function () {{
      var cat = b.dataset.cat;
      buttons.forEach(function (o) {{ o.setAttribute('aria-pressed', String(o === b)); }});
      var shown = 0;
      cards.forEach(function (c) {{
        var on = cat === 'all' || c.dataset.cat === cat;
        c.hidden = !on;
        if (on) shown++;
      }});
      if (empty) empty.hidden = shown !== 0;
    }});
  }});
}})();
</script>
</body>
</html>
"""
    path = os.path.join(ROOT, "blog.html")
    open(path, "w", encoding="utf-8").write(out)
    return path


def build_feed(posts):
    from datetime import datetime, timezone

    def rfc822(iso):
        y, m, d = (int(x) for x in iso.split("-"))
        return datetime(y, m, d, tzinfo=timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    items = "\n".join(
        f"""    <item>
      <title>{e(p['title'])}</title>
      <link>{SITE}/{p['slug']}.html</link>
      <guid isPermaLink="true">{SITE}/{p['slug']}.html</guid>
      <pubDate>{rfc822(p['date'])}</pubDate>
      <category>{e(CATEGORIES[p['category']])}</category>
      <description>{e(p['description'])}</description>
    </item>"""
        for p in posts
    )
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>UnityWebWorks blog</title>
    <link>{SITE}/blog.html</link>
    <atom:link href="{SITE}/blog-feed.xml" rel="self" type="application/rss+xml"/>
    <description>Guides on websites, WhatsApp automation, Google Ads and SEO from UnityWebWorks, Hyderabad.</description>
    <language>en-in</language>
    <lastBuildDate>{rfc822(posts[0]['date'])}</lastBuildDate>
{items}
  </channel>
</rss>
"""
    path = os.path.join(ROOT, "blog-feed.xml")
    open(path, "w", encoding="utf-8").write(feed)
    return path


def main():
    posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
    by_slug = {p["slug"]: p for p in posts}
    written = [build_index(posts), build_feed(posts)]
    for p in posts:
        written.append(build_post(p, by_slug))
    for path in written:
        print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
