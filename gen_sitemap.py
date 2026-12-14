#!/usr/bin/env python3
"""Regenerate sitemap.xml (run after each catalog update).

The storefront has no per-item pages (every card links to eBay), so the
sitemap lists the homepage only. Emitting /i/<ebay_id> URLs made Google
report Not found (404) for every item (Search Console WNC-20237597).
"""
import html
BASE = "https://replaycollection.com/"
lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
         '  <url><loc>%s</loc><changefreq>daily</changefreq><priority>1.0</priority></url>' % html.escape(BASE)]
lines.append('</urlset>')
open("sitemap.xml", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("sitemap.xml written: 1 url (homepage only)")
