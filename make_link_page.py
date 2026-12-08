"""Builds public_link/index.html: your permanent page. It shows today's tunnel link inside it, so the address bar keeps your nice link.
Run: python make_link_page.py https://xxxx.trycloudflare.com   (start.command does this for you)"""
import os, re, sys
from html import escape
import app

url = sys.argv[1].strip().rstrip("/") if len(sys.argv) > 1 else ""
if not re.fullmatch(r"https://[A-Za-z0-9.-]+", url):
    sys.exit("Give the https:// link printed in Terminal.")
s = app.S()
out = os.path.join(app.BASE, "public_link")
os.makedirs(out, exist_ok=True)
one = escape(app.one_line(s["event_name"]))
page = f"""<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>{one}</title><meta property="og:title" content="{one}">
<meta property="og:description" content="{escape(s['date'])} - {escape(s['venue'])}">
<style>html,body{{margin:0;height:100%;overflow:hidden;background:#07071a}}iframe{{border:0;width:100%;height:100vh;height:100dvh;display:block}}</style>
</head><body><iframe src="{url}" title="{one}" allow="clipboard-write"></iframe></body></html>"""
with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
    f.write(page)
print("Link page ready:", os.path.join(out, "index.html"))
