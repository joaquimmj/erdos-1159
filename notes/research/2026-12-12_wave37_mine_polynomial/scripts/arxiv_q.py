#!/usr/bin/env python3
"""arXiv API search helper. Usage: python3 arxiv_q.py OUT.json 'query1' 'query2' ...
Each query is an arXiv API search_query string (e.g. 'ti:"blocking sets" AND abs:prime').
Writes id / title / first author / year (metadata only)."""
import json, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
NS = {"a": "http://www.w3.org/2005/Atom"}
res = {}
for q in sys.argv[2:]:
    u = "http://export.arxiv.org/api/query?max_results=12&search_query=" + urllib.parse.quote(q)
    try:
        root = ET.fromstring(urllib.request.urlopen(u.replace("http://", "https://"), timeout=60).read())
        hits = []
        for e in root.findall("a:entry", NS):
            hits.append({"id": e.find("a:id", NS).text.rsplit("/", 1)[-1],
                         "title": " ".join(e.find("a:title", NS).text.split()),
                         "authors": [x.find("a:name", NS).text for x in e.findall("a:author", NS)][:4],
                         "published": e.find("a:published", NS).text[:10]})
        res[q] = hits
    except Exception as ex:
        res[q] = [{"error": str(ex)}]
    time.sleep(3)
json.dump(res, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
for q, hs in res.items():
    print("==", q)
    for h in hs:
        print("  ", h.get("id"), h.get("published"), "|", (h.get("title") or h.get("error"))[:90], "|", ", ".join(h.get("authors", [])[:3]))
