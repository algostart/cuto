"""Build static site from output/ markdown and HTML files into site/ directory.
Auto-discovers blog posts and landing pages — no hardcoded slugs.
Optionally injects GA4 + outbound click tracking into all HTML pages."""

import re
import shutil
import markdown
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"
SITE = ROOT / "site"
SITE_NAME = "AI Tools Hub"

FORMAT_COLORS = {
    "review": "#818cf8", "comparison": "#fb7185", "tutorial": "#c084fc",
    "how-to": "#c084fc", "listicle": "#fbbf24", "article": "#818cf8",
}

LANDING_NAME_MAP = {
    "program-1": "vidnoz", "program-2": "copyai", "program-3": "framer",
    "showcase-1": "vidnoz-showcase", "showcase-2": "copyai-showcase",
    "squeeze-lead-capture": "lead-capture",
}

def read_dotenv(path: Path) -> dict:
    env = {}
    if not path.exists():
        return env
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip()
    return env


def ga4_snippet(measurement_id: str) -> str:
    mid = (measurement_id or "").strip()
    if not mid:
        return ""
    # gtag.js loader + config
    return f"""
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={mid}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{mid}');
  </script>""".rstrip()


def inject_into_head(html: str, injection: str) -> str:
    if not injection:
        return html
    if "googletagmanager.com/gtag/js" in html:
        return html
    idx = html.lower().rfind("</head>")
    if idx == -1:
        return html
    return html[:idx] + injection + "\n" + html[idx:]


def inject_ga4_into_site(measurement_id: str) -> None:
    inj = ga4_snippet(measurement_id)
    if not inj:
        print("  GA4: not configured (set GA4_MEASUREMENT_ID in .env)")
        return
    updated = 0
    for f in SITE.rglob("*.html"):
        html = f.read_text(encoding="utf-8", errors="ignore")
        new_html = inject_into_head(html, inj)
        if new_html != html:
            f.write_text(new_html, encoding="utf-8")
            updated += 1
    print(f"  GA4 injected into {updated} HTML files")


def parse_frontmatter(text):
    meta = {}
    body = text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if m:
        for line in m.group(1).split("\n"):
            if ":" in line:
                key, val = line.split(":", 1)
                meta[key.strip().lower()] = val.strip()
        body = m.group(2)
    return meta, body


def discover_blog_posts():
    """Auto-discover blog posts from output/blog/ markdown files."""
    posts_map = {}
    blog_dir = OUTPUT / "blog"
    if not blog_dir.exists():
        return posts_map
    for md_file in sorted(blog_dir.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        meta, _ = parse_frontmatter(text)
        slug = meta.get("slug", md_file.stem)
        fmt = meta.get("format", "article")
        color = FORMAT_COLORS.get(fmt, "#818cf8")
        posts_map[md_file.name] = (slug, fmt.capitalize(), color)
    return posts_map


def discover_landing_pages():
    """Auto-discover landing pages from output/landing/ HTML files."""
    pages = {}
    landing_dir = OUTPUT / "landing"
    if not landing_dir.exists():
        return pages
    for html_file in sorted(landing_dir.glob("*.html")):
        if html_file.name == "webinar-registration.html":
            continue
        slug = LANDING_NAME_MAP.get(html_file.stem, html_file.stem)
        pages[html_file.name] = slug
    return pages


def nav_html(depth=0):
    prefix = "../" * depth
    return f"""<nav class="nav">
  <div class="container">
    <a href="{prefix}index.html" class="nav-brand">AI Tools Hub</a>
    <ul class="nav-links">
      <li><a href="{prefix}blog/index.html">Blog</a></li>
      <li><a href="{prefix}links/index.html">All Tools</a></li>
      <li><a href="{prefix}webinar/index.html">Webinar</a></li>
    </ul>
  </div>
</nav>"""


def footer_html():
    return """<footer class="footer">
  <div class="container">
    <p>&copy; 2026 AI Tools Hub</p>
    <p style="margin-top:6px;font-size:.75rem">Disclosure: This site contains affiliate links. We may earn a commission at no extra cost to you.</p>
  </div>
</footer>
<script>
document.querySelectorAll('.reveal').forEach(el => {
  new IntersectionObserver(([e]) => { if(e.isIntersecting){e.target.classList.add('visible');} }, {threshold:.1}).observe(el);
});

// Outbound click tracking (GA4)
document.addEventListener('click', function(e){
  const a = e.target && e.target.closest ? e.target.closest('a') : null;
  if(!a) return;
  const href = a.getAttribute('href') || '';
  if(!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return;
  let url;
  try { url = new URL(href, window.location.href); } catch { return; }
  if(url.hostname === window.location.hostname) return;
  if(typeof window.gtag !== 'function') return;
  window.gtag('event', 'outbound_click', {
    link_url: url.href,
    link_text: (a.textContent || '').trim().slice(0, 120),
    page_path: window.location.pathname
  });
}, {capture: true});
</script>"""


def wrap_page(title, description, body_html, depth=0):
    prefix = "../" * depth
    css_path = f"{prefix}assets/css/style.css"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — {SITE_NAME}</title>
  <meta name="description" content="{description}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Bricolage+Grotesque:wght@700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css_path}">
</head>
<body>
{nav_html(depth)}
{body_html}
{footer_html()}
</body>
</html>"""


def build_blog_posts(blog_slugs):
    posts = []
    md_converter = markdown.Markdown(extensions=["tables", "fenced_code"])

    for filename, (slug, fmt, color) in blog_slugs.items():
        src = OUTPUT / "blog" / filename
        if not src.exists():
            print(f"  SKIP {filename}")
            continue

        text = src.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        md_converter.reset()
        html_body = md_converter.convert(body)

        title = meta.get("title", slug.replace("-", " ").title())
        desc = meta.get("meta description", title)[:160]

        tag_style = f"background:rgba({int(color[1:3],16)},{int(color[3:5],16)},{int(color[5:7],16)},.15);color:{color}"

        article_html = f"""<div class="article-header">
  <div class="container">
    <span class="tag" style="{tag_style};display:inline-block;padding:4px 12px;border-radius:6px;font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em;margin-bottom:16px">{fmt}</span>
    <h1>{title}</h1>
    <p class="article-meta">{date.today().strftime('%B %Y')} &bull; AI Tools Hub &bull; 10 min read</p>
  </div>
</div>
<div class="article-body reveal">
{html_body}
</div>"""

        page = wrap_page(title, desc, article_html, depth=2)
        dest = SITE / "blog" / slug / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        posts.append({"slug": slug, "title": title, "desc": desc, "format": fmt, "color": color})
        print(f"  BLOG {slug}/index.html")

    return posts


def build_blog_listing(posts):
    cards = ""
    for p in posts:
        c = p['color']
        tag_style = f"background:rgba({int(c[1:3],16)},{int(c[3:5],16)},{int(c[5:7],16)},.15);color:{c}"
        cards += f"""<a href="{p['slug']}/index.html" class="card reveal" style="text-decoration:none;color:inherit">
  <span class="tag" style="{tag_style}">{p['format']}</span>
  <h3>{p['title']}</h3>
  <p>{p['desc'][:120]}...</p>
  <span style="color:var(--accent);font-weight:600;font-size:.88rem;margin-top:auto">Read article &rarr;</span>
</a>\n"""

    body = f"""<section style="padding-top:48px">
  <div class="container">
    <div class="section-label">All Articles</div>
    <h2>Blog</h2>
    <p class="section-sub">In-depth reviews, step-by-step tutorials, and honest comparisons of the best AI tools.</p>
    <div class="card-grid">
{cards}
    </div>
  </div>
</section>"""

    page = wrap_page("Blog", "Reviews, tutorials, and comparisons of the best AI tools for creators and marketers.", body, depth=1)
    dest = SITE / "blog" / "index.html"
    dest.write_text(page, encoding="utf-8")
    print("  BLOG listing/index.html")


def copy_landing_pages(landing_map):
    for filename, slug in landing_map.items():
        src = OUTPUT / "landing" / filename
        if not src.exists():
            continue
        dest = SITE / "landing" / slug / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        print(f"  LANDING {slug}/index.html")

    for name, src_path, dest_path in [
        ("LINKS", OUTPUT / "hub" / "bio-link.html", SITE / "links" / "index.html"),
        ("WEBINAR", OUTPUT / "landing" / "webinar-registration.html", SITE / "webinar" / "index.html"),
    ]:
        if src_path.exists():
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_path, dest_path)
            print(f"  {name} index.html")


def build_sitemap(blog_slugs, landing_map):
    urls = ["index.html", "blog/index.html", "links/index.html", "webinar/index.html"]
    for _, (slug, _, _) in blog_slugs.items():
        urls.append(f"blog/{slug}/index.html")
    for slug in landing_map.values():
        urls.append(f"landing/{slug}/index.html")

    today = date.today().isoformat()
    entries = ""
    for u in urls:
        entries += f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq></url>\n"

    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}</urlset>'
    (SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: sitemap.xml\n", encoding="utf-8")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    print("  SEO sitemap.xml + robots.txt")


def main():
    print("Building site (v3 - dynamic discovery)...")
    SITE.mkdir(parents=True, exist_ok=True)

    dotenv = read_dotenv(ROOT / ".env")
    ga4_id = os.environ.get("GA4_MEASUREMENT_ID") or dotenv.get("GA4_MEASUREMENT_ID", "")

    blog_slugs = discover_blog_posts()
    landing_map = discover_landing_pages()
    print(f"  Discovered {len(blog_slugs)} blog posts, {len(landing_map)} landing pages")

    print("\n[1/4] Blog posts")
    posts = build_blog_posts(blog_slugs)

    print("\n[2/4] Blog listing")
    build_blog_listing(posts)

    print("\n[3/4] Landing pages + links + webinar")
    copy_landing_pages(landing_map)

    print("\n[4/4] Sitemap & robots.txt")
    build_sitemap(blog_slugs, landing_map)

    print("\n[post] GA4 injection")
    inject_ga4_into_site(ga4_id)

    total = sum(1 for _ in SITE.rglob("*") if _.is_file())
    print(f"\nDone! {total} files in site/")


if __name__ == "__main__":
    main()
