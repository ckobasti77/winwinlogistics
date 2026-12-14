#!/usr/bin/env python3
import json, os, subprocess, time, urllib.parse
API = "https://commons.wikimedia.org/w/api.php"; UA = "sitebuild-crew/1.0"
OUT = os.path.join(os.path.dirname(__file__), "candidates")
def api(**p):
    qs = urllib.parse.urlencode({"action":"query","format":"json",**p})
    for a in range(4):
        r = subprocess.run(["curl","-sS","-A",UA,API+"?"+qs],capture_output=True,text=True)
        if r.stdout.strip().startswith("{"): return json.loads(r.stdout)
        time.sleep(2+a*2)
    raise RuntimeError(r.stderr[:150])

def handle(pages, tag):
    shown=0
    for p in sorted(pages, key=lambda x:x.get("index",99)):
        if "imageinfo" not in p: continue
        ii=p["imageinfo"][0]; md=ii.get("extmetadata",{}); lic=md.get("LicenseShortName",{}).get("value","?")
        if not lic.startswith(("CC0","CC BY","Public domain")): continue
        if (ii.get("width") or 0) < 1400: continue
        t=p["title"]; low=t.lower()
        if any(x in low for x in (".djvu",".pdf",".tif","toy","model","drawing","painting","logo","map","cartoon")): continue
        artist=" ".join((md.get("Artist",{}).get("value") or "?").split())
        slug="".join(c if c.isalnum() else "-" for c in t.replace("File:","").rsplit(".",1)[0])[:55].strip("-").lower()
        print(f'[{tag}] {t} | {lic} | {ii["width"]}x{ii["height"]} | {artist[:44]}')
        rec={"slug":slug,"title":t,"license":lic,"page":ii.get("descriptionurl"),
             "thumb":ii.get("thumburl"),"full":ii.get("url")}
        subprocess.run(["curl","-sS","-A",UA,"-L",rec["thumb"],"-o",os.path.join(OUT,"drv-"+slug+".thumb.jpg")])
        shown+=1
        if shown>=4: break

# 1) Category scan: truck drivers / trucker portraits
for cat in ["Category:Truck drivers", "Category:Semi truck drivers", "Category:Truck drivers of the United States"]:
    try:
        d=api(generator="categorymembers", gcmtitle=cat, gcmtype="file", gcmlimit="20",
              prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth="1200")
        handle(d.get("query",{}).get("pages",{}).values(), cat)
    except Exception as e:
        print("ERR", cat, e)
    time.sleep(1)

# 2) Free-text searches
for theme in ["truck driver portrait", "trucker with his truck", "semi truck driver diner",
              "man standing next to semi truck", "truck driver cb radio cab"]:
    try:
        d=api(generator="search", gsrsearch=theme+" license:free -filetype:video",
              gsrnamespace="6", gsrlimit="12", prop="imageinfo",
              iiprop="url|size|extmetadata", iiurlwidth="1200")
        handle(d.get("query",{}).get("pages",{}).values(), theme)
    except Exception as e:
        print("ERR", theme, e)
    time.sleep(1)
