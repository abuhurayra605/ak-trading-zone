import datetime, html, os, urllib.request
import xml.etree.ElementTree as ET

FEEDS = {
    "TechCrunch AI": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Hacker News": "https://hnrss.org/frontpage",
}

body = ""
for name, url in FEEDS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "technews"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
        items = ""
        for item in root.findall(".//item")[:8]:
            title = html.escape(item.findtext("title", "").strip())
            link = item.findtext("link", "").strip()
            if link.startswith("https://"):
                items += f'<li><a href="{html.escape(link)}">{title}</a></li>\n'
        if items:
            body += f"<h2>{name}</h2>\n<ul>\n{items}</ul>\n"
    except Exception as e:
        print("Failed:", name, e)

if not body:
    raise SystemExit("No news found, keeping the old site")

now = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y, %H:%M UTC")
os.makedirs("site", exist_ok=True)
with open("site/index.html", "w", encoding="utf-8") as f:
    f.write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tech & AI News</title>
<style>body{{font-family:sans-serif;max-width:640px;margin:auto;padding:16px;line-height:1.5}}li{{margin:10px 0}}</style>
</head><body><h1>Tech & AI News</h1><p>Updated: {now}</p>
{body}</body></html>""")
print("Done")
