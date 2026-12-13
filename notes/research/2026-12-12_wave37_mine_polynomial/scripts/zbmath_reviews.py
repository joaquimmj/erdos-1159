#!/usr/bin/env python3
"""Fetch zbMATH Open records (API) for a list of title queries.

Usage: python3 zbmath_reviews.py META_OUT.json SCRATCH_DIR "title query 1" ...
META_OUT.json (for the repo) gets metadata only: zbl identifier, title, authors, year,
source, DOI, MSC. Review texts are third-party text: they are written to SCRATCH_DIR
(outside the repo) for reading and are never stored in the repository.
"""
import json, os, sys, time, urllib.parse, urllib.request

def search(q):
    u = ("https://api.zbmath.org/v1/document/_search?results_per_page=3&page=0&search_string="
         + urllib.parse.quote(q))
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "lit-lookup/0.1"}), timeout=60) as r:
        return json.loads(r.read().decode()).get("result", [])

meta, scratch = {}, sys.argv[2]
os.makedirs(scratch, exist_ok=True)
for i, q in enumerate(sys.argv[3:]):
    try:
        res = search(q)
    except Exception as e:
        meta[q] = [{"error": str(e)}]; continue
    rows = []
    for d in res:
        title = (d.get("title") or {}).get("title")
        src = d.get("source", {}).get("source")
        doi = next((l.get("identifier") for l in d.get("links", []) if l.get("type") == "doi"), None)
        rows.append({"zbl": d.get("identifier"), "title": title, "year": d.get("year"), "source": src,
                     "authors": [a.get("name") for a in d.get("contributors", {}).get("authors", [])],
                     "doi": doi, "msc": [m.get("code") for m in d.get("msc", [])],
                     "has_review": any(c.get("contribution_type") == "review" for c in d.get("editorial_contributions", []))})
        with open(os.path.join(scratch, "zb_%02d_%s.txt" % (i, d.get("identifier"))), "w") as f:
            f.write("%s\n%s\n%s\n\n" % (title, src, doi))
            for c in d.get("editorial_contributions", []):
                f.write((c.get("text") or "") + "\n\n")
    meta[q] = rows
    time.sleep(1)
json.dump(meta, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
for q, rows in meta.items():
    print("==", q)
    for r in rows:
        print("  ", r.get("zbl"), r.get("year"), (r.get("title") or r.get("error") or "")[:80], "|", r.get("doi"), "| review" if r.get("has_review") else "")
