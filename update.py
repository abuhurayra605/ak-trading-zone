import datetime, html, os, re
import urllib.request as u
import xml.etree.ElementTree as ET

FEEDS = {
 "Crypto - Events This Week": "https://news.google.com/rss/search?q=crypto+token+unlock+OR+ETF+OR+upgrade+when:7d&hl=en-US&gl=US&ceid=US:en",
 "Forex - Fed": "https://www.federalreserve.gov/feeds/press_all.xml",
 "Forex - ECB": "https://www.ecb.europa.eu/rss/press.html",
 "Crypto - Latest": "https://news.google.com/rss/search?q=bitcoin+crypto+when:1d&hl=en-US&gl=US&ceid=US:en",
 "Crypto - Cointelegraph":
  "https://cointelegraph.com/rss",
 "Crypto - Decrypt":
  "https://decrypt.co/feed",
 "Gold - Latest": "https://news.google.com/rss/search?q=gold+price+when:1d&hl=en-US&gl=US&ceid=US:en",
 "Gold & Commodities":
  "https://www.investing.com/"
  "rss/news_11.rss",
 "Forex Trading": "https://news.google.com/rss/search?q=forex+market+when:1d&hl=en-US&gl=US&ceid=US:en",
 "Stock Market":
  "https://www.investing.com/"
  "rss/news_25.rss",
}

def get(url):
  r = u.Request(url,
    headers={"User-Agent": "Mozilla/5.0"})
  return u.urlopen(r, timeout=20).read()

def pic(item, link):
  if 'news.google' in link:
    return ''
  for e in item.iter():
    t = e.tag.split("}")[-1]
    if t in ("content","thumbnail","enclosure"):
      s = e.get("url", "")
      kind = e.get("type", "image")
      if s and kind.startswith("image"):
        return s
  try:
    p = get(link).decode("utf-8", "ignore")
    for m in re.findall(r"<meta[^>]+>", p):
      if "og:image" in m:
        c = re.search(r'content="([^"]+)"', m)
        if c:
          return html.unescape(c[1])
  except Exception:
    pass
  return ""

body = ""
for name, url in FEEDS.items():
  try:
    root = ET.fromstring(get(url))
    cards = ""
    for i in root.findall(".//item")[:8]:
      t = i.findtext("title", "").strip()
      l = i.findtext("link", "").strip()
      if not l.startswith("https://"):
        continue
      s = pic(i, l)
      img = ""
      if s.startswith("https://"):
        img = ('<img src="' + html.escape(s)
          + '" loading="lazy" alt=""'
          + ' referrerpolicy="no-referrer">')
      cards += ('<a href="' + html.escape(l)
        + '">' + img + "<b>"
        + html.escape(t) + "</b></a>\n")
    if cards:
      body += "<h2>" + name + "</h2>" + cards
  except Exception as e:
    print("Failed:", name, e)

if not body:
  raise SystemExit("No news")

css = """
body{background:#0b1020;color:#eee;
max-width:720px;margin:auto;padding:16px;
font-family:sans-serif}
h1{background:#6d5dfc;padding:24px;
border-radius:16px;text-align:center}
h2{color:#5fd4ff}
a{display:block;background:#161d33;
margin:12px 0;border-radius:14px;
overflow:hidden;color:#eee;
text-decoration:none}
img{width:100%;aspect-ratio:16/9;
object-fit:cover;display:block}
b{display:block;padding:12px}
"""
now = datetime.datetime.now(
  datetime.timezone.utc)
now = now.strftime("%d %b %Y, %H:%M UTC")
os.makedirs("site", exist_ok=True)
with open("site/index.html", "w",
    encoding="utf-8") as f:
  f.write('<!doctype html><meta charset="utf-8"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon.svg">'
    '<meta name="viewport" content='
    '"width=device-width,initial-scale=1">'
    "<title>Ak-Trading-Zone</title>"
    "<style>" + css + open("3d.css").read() + "</style>"
    "<h1>Ak-Trading-Zone</h1>"
    "<p>Updated: " + now + "</p>" + body
    + open("app.html").read() + open("live.html").read() + open("links.html").read() + open("extra.html").read() + open("watch.html").read() + open("week.html").read() + open("about.html").read() + open("tools.html").read() + open("calc.html").read() + open("pro.html").read())
print("Done")
import shutil
shutil.copytree("static", "site", dirs_exist_ok=True)
exec(open("ff.py").read())
