#!/usr/bin/env python3
"""Climbing spots snapshot for the place picker: OpenStreetMap's crags, climbing areas and boulders in Norway (the
country's boundary in OpenStreetMap; climbing=crag|area|boulder, or sport=climbing with no climbing tag; indoor walls, buildings and single routes
left out), the tags trimmed as the viewer stores them, written to site/climb_no.json. Rerun to refresh it.
Data © OpenStreetMap contributors, ODbL 1.0."""
import json, sys, time, urllib.parse, urllib.request

SERVERS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass-api.de/api/interpreter",
           "https://overpass.private.coffee/api/interpreter"]
Q = ('[out:json][timeout:300];area["ISO3166-1"="NO"][admin_level=2]->.no;(nwr["climbing"~"^(crag|area|boulder)$"](area.no);'
     'nwr["sport"="climbing"][!"climbing"]["leisure"!="sports_centre"]["indoor"!="yes"][!"building"](area.no););out tags center;')
TAGS = ["name", "climbing:routes", "climbing:grade:french:min", "climbing:grade:french:max", "climbing:grade:uiaa:min",
        "climbing:grade:uiaa:max", "climbing:sport", "climbing:trad", "climbing:boulder", "climbing:toprope",
        "climbing:ice", "climbing:rock", "website"]


def fetch():
    for u in SERVERS:
        try:
            req = urllib.request.Request(u, urllib.parse.urlencode({"data": Q}).encode(), {"User-Agent": "3d_terrain climb_spots.py"})
            return json.load(urllib.request.urlopen(req, timeout=320))
        except Exception as e:
            print(u, "failed:", e, file=sys.stderr)
    sys.exit("no Overpass server answered")


a = []
for el in fetch()["elements"]:
    T, c = el.get("tags", {}), el.get("center", {})
    la, lo = el.get("lat", c.get("lat")), el.get("lon", c.get("lon"))
    if la is None:
        continue
    k = T.get("climbing")
    a.append({"la": round(la, 5), "lo": round(lo, 5), "t": {t: T[t] for t in TAGS if T.get(t)}, "id": "%s/%s" % (el["type"], el["id"]),
              "k": k if k in ("area", "boulder") else "crag"})
a.sort(key=lambda x: x["id"])
out = {"t": int(time.time() * 1000), "src": "© OpenStreetMap contributors, ODbL 1.0", "a": a}
with open("site/climb_no.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), len(a), "spots → site/climb_no.json")
