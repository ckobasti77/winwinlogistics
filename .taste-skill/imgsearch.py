#!/usr/bin/env python3
"""Query Wikimedia Commons for commercial-OK photos per theme; print candidates."""
import json, subprocess, urllib.parse

API = "https://commons.wikimedia.org/w/api.php"
THEMES = [
    "semi truck driving highway",
    "truck rain night headlights highway",
    "loading dock semi trailer warehouse",
    "truck driver portrait cab",
    "freight truck countryside road",
    "bridge highway truck panorama",
    "container truck road",
    "highway overpass truck view",
]

def q(term):
    qs = urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"{term} license:free -filetype:video",
        "gsrnamespace": "6", "gsrlimit": "10",
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1200",
    })
    out = ""
    for attempt in range(3):
        r = subprocess.run(["curl", "-sS", "--retry", "2", "-A", "sitebuild-crew/1.0 (contact: dev@example.com)", API + "?" + qs],
                           capture_output=True, text=True)
        if r.stdout.strip().startswith("{"):
            out = r.stdout
            break
        import time; time.sleep(2 + attempt * 2)
    if not out:
        raise ValueError(f"curl failed: {r.stderr[:120]}")
    return json.loads(out)

for theme in THEMES:
    try:
        d = q(theme)
    except Exception as e:
        print(f"ERR {theme}: {e}")
        continue
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 99)):
        ii = p.get("imageinfo", [{}])[0]
        md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        ok = lic.startswith("CC0") or (lic.startswith("CC BY") and "SA" not in lic) or lic == "Public domain"
        w, h = ii.get("width") or 0, ii.get("height") or 0
        if ok and w >= 1800 and w > h and ".svg" not in p.get("title", "").lower():
            artist = " ".join((md.get("Artist", {}).get("value") or "?").split())[:70]
            print(f"{theme} || {p['title']} || {lic} || {artist} || {ii.get('thumburl')}")
