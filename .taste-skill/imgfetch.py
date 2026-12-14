#!/usr/bin/env python3
"""Fetch specific Commons files + extra themed searches; save thumbs + credits manifest."""
import json, os, subprocess, time, urllib.parse

API = "https://commons.wikimedia.org/w/api.php"
UA = "sitebuild-crew/1.0 (contact: dev@example.com)"
OUT = os.path.join(os.path.dirname(__file__), "candidates")
os.makedirs(OUT, exist_ok=True)

def api(**params):
    qs = urllib.parse.urlencode({"action": "query", "format": "json", **params})
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-A", UA, API + "?" + qs], capture_output=True, text=True)
        if r.stdout.strip().startswith("{"):
            return json.loads(r.stdout)
        time.sleep(2 + attempt * 2)
    raise RuntimeError(r.stderr[:200])

def info(titles):
    d = api(titles="|".join(titles), prop="imageinfo",
            iiprop="url|size|extmetadata", iiurlwidth="1200")
    return d.get("query", {}).get("pages", {})

def emit(page, thumb_key="thumburl"):
    ii = page["imageinfo"][0]; md = ii.get("extmetadata", {})
    artist = " ".join((md.get("Artist", {}).get("value") or "?").split())
    slug = page["title"].replace("File:", "").rsplit(".", 1)[0]
    slug = "".join(c if c.isalnum() else "-" for c in slug)[:60].strip("-").lower()
    rec = {
        "slug": slug, "title": page["title"],
        "artist": artist, "license": md.get("LicenseShortName", {}).get("value", "?"),
        "page": ii.get("descriptionurl"), "thumb": ii.get(thumb_key),
        "full": ii.get("url"), "w": ii.get("width"), "h": ii.get("height"),
    }
    thumb_path = os.path.join(OUT, slug + ".thumb.jpg")
    subprocess.run(["curl", "-sS", "-A", UA, "-L", rec["thumb"], "-o", thumb_path])
    print(f'{rec["title"]} | {rec["license"]} | {rec["w"]}x{rec["h"]} | thumb={thumb_path}')
    return rec

POOL = [
    "File:Colorful Semi-Trucks.jpg",
    "File:Highway 5 (23907406419).jpg",
    "File:Truck 44.jpg",
    "File:Twilight at a truck stop in Minnesota.jpg",
    "File:NB Fort Pierce Service Plaza; Truck Parking & Hwy Patrol Troop K.jpg",
    "File:NB Amazon Prime Container Truck @ WPB Service Plaza.jpg",
    "File:Midwestern USA at Night with Aurora Borealis - NASA Earth Observatory.jpg",
    "File:20110731 Dinner at the Yukon River truck stop (2).jpg",
]
records = [emit(p) for p in info(POOL).values() if "imageinfo" in p]

EXTRA_THEMES = [
    "truck driver smiling portrait",
    "semi truck mountain road curve",
    "truck steering wheel road trip cab",
    "night highway interchange aerial",
    "semi truck rain windshield",
]
seen = set(POOL)
for theme in EXTRA_THEMES:
    d = api(generator="search", gsrsearch=theme + " license:free", gsrnamespace="6",
            gsrlimit="6", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth="1200")
    pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 99))
    made = 0
    for p in pages:
        if "imageinfo" not in p or p["title"] in seen:
            continue
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        ok = lic.startswith(("CC0", "CC BY", "Public domain"))
        if ok and (ii.get("width") or 0) >= 1600 and ".svg" not in p["title"].lower():
            seen.add(p["title"]); records.append(emit(p)); made += 1
        if made >= 2:
            break
    time.sleep(1)

with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(records, f, indent=1)
print(f"\nTOTAL {len(records)} candidates in {OUT}")
