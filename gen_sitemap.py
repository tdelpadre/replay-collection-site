#!/usr/bin/env python3
"""Regenerate sitemap.xml from catalog.json (run after each catalog update)."""
import json, html
BASE = "https://replaycollection.com/"
cat = json.load(open("catalog.json", encoding="utf-8"))
items = cat.get("items", cat) if isinstance(cat, dict) else cat
ids, seen = [], set()
for it in items:
    eid = str(it.get("ebay_id") or "").strip()
    if eid and eid not in seen:
        seen.add(eid); ids.append(eid)
lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
         '  <url><loc>%s</loc><changefreq>daily</changefreq><priority>1.0</priority></url>' % html.escape(BASE)]
for eid in ids:
    lines.append('  <url><loc>%si/%s</loc><changefreq>daily</changefreq></url>' % (html.escape(BASE), html.escape(eid, True)))
lines.append('</urlset>')
open("sitemap.xml", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("sitemap.xml written: %d urls (1 home + %d items)" % (len(ids) + 1, len(ids)))
