import datetime, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
today = datetime.date.today().isoformat()
SKIP_DIRS = {"blog", "docs", "scripts", "social-queue", "build-in-public", "founder-story"}

urls = [
    ("https://opengtm.online/", "1.0"),
    ("https://opengtm.online/blog/", "0.9"),
]
for entry in sorted(os.listdir(ROOT)):
    if entry.startswith(".") or entry in SKIP_DIRS:
        continue
    idx = os.path.join(ROOT, entry, "index.html")
    if os.path.isfile(idx):
        urls.append((f"https://opengtm.online/{entry}/", "0.9"))

for p in sorted(glob.glob(os.path.join(ROOT, "blog", "posts", "*.html"))):
    rel = os.path.relpath(p, ROOT).replace("\\", "/")
    urls.append(("https://opengtm.online/" + rel, "0.8"))

lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, prio in urls:
    lines.append(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{prio}</priority></url>")
lines.append("</urlset>\n")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("SITEMAP_AUTO_UPDATED:", len(urls), "urls")
