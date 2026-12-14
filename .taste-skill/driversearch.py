#!/usr/bin/env python3
import json, os, subprocess, time, urllib.parse
API = "https://commons.wikimedia.org/w/api.php"; UA = "sitebuild-crew/1.0"
OUT = os.path.join(os.path.dirname(__file__), "candidates"); os.makedirs(OUT, exist_ok=True)
def api(**p):
    qs = urllib.parse.urlencode({"action":"query","format":"json",**p})
    for a in range(4):
        r = subprocess.run(["curl","-sS","-A",UA,API+"?"+qs],capture_output=True,text=True)
        if r.stdout.strip().startswith("{"): return json.loads(r.stdout)
        time.sleep(2+a*2)
    raise RuntimeError(r.stderr[:150])
recs=[]
for theme in ["truck driver portrait cab","truck driver smiling with truck",
              "man driving semi truck cab interior","truck driver standing next to semi truck",
              "CDL truck driver"]:
    d = api(generator="search", gsrsearch=theme+" license:free -filetype:video",
            gsrnamespace="6", gsrlimit="12", prop="imageinfo",
            iiprop="url|size|extmetadata", iiurlwidth="1200")
    pages = sorted(d.get("query",{}).get("pages",{}).values(), key=lambda x:x.get("index",99))
    shown=0
    for p in pages:
        if "imageinfo" not in p: continue
        ii=p["imageinfo"][0]; md=ii.get("extmetadata",{}); lic=md.get("LicenseShortName",{}).get("value","?")
        if not lic.startswith(("CC0","CC BY","Public domain")): continue
        if (ii.get("width") or 0) < 1400: continue
        t=p["title"]
        if any(x in t.lower() for x in (".djvu",".pdf","old ","antique","vintage","19","18")): continue
        artist=" ".join((md.get("Artist",{}).get("value") or "?").split())
        slug="".join(c if c.isalnum() else "-" for c in t.replace("File:","").rsplit(".",1)[0])[:55].strip("-").lower()
        print(f'{t} | {lic} | {ii["width"]}x{ii["height"]} | {artist[:50]}')
        rec={"slug":slug,"title":t,"artist":artist,"license":lic,"page":ii.get("descriptionurl"),
             "thumb":ii.get("thumburl"),"full":ii.get("url"),"w":ii["width"],"h":ii["height"]}
        subprocess.run(["curl","-sS","-A",UA,"-L",rec["thumb"],"-o",os.path.join(OUT,slug+".thumb.jpg")])
        recs.append(rec); shown+=1
        if shown>=3: break
    time.sleep(1)
with open(os.path.join(OUT,"drivers.json"),"w") as f: json.dump(recs,f,indent=1)
print("TOTAL",len(recs))
