#!/usr/bin/env python3
"""Merge and deduplicate the raw sweep answers into metadata-only JSON.

Usage: python3 extract.py RAWDIR [RAWDIR2 ...] > ../data/candidates.json
Reads raw_zbmath.json, raw_openalex.json, raw_s2.json from the given directories.
Output: one record per work (key = lower-case DOI, else zbMATH id, else normalised title) with
title, authors, year, doi, zbl, msc, venue, and the list of (source, query) hits.
No abstracts or review texts are written (they stay in local scratch).
By default only records whose title matches KEY are written (--all for every record).
Use --triage to print a human-readable list with relevance flags instead.
"""
import json, os, re, sys

def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()

recs = {}
title_index = {}

def add(key_doi, zbl, title, authors, year, venue, msc, src, q, text=""):
    doi = (key_doi or "").lower().replace("https://doi.org/", "") or None
    nt = norm_title(title)
    key = doi or (("zbl:" + zbl) if zbl else None) or ("t:" + nt)
    if key not in recs and nt in title_index:
        key = title_index[nt]
    r = recs.setdefault(key, {"title": title, "authors": authors, "year": year, "doi": doi,
                              "zbl": zbl, "msc": msc, "venue": venue, "hits": [], "_text": ""})
    title_index.setdefault(nt, key)
    for f, v in (("doi", doi), ("zbl", zbl), ("msc", msc), ("venue", venue), ("year", year)):
        if not r.get(f) and v:
            r[f] = v
    r["hits"].append([src, q])
    if text and len(text) > len(r["_text"]):
        r["_text"] = text

def load(d):
    p = os.path.join(d, "raw_zbmath.json")
    if os.path.exists(p):
        for q, ans in json.load(open(p)).items():
            for x in (ans.get("result") or []):
                doi = next((l["identifier"] for l in x.get("links") or [] if l.get("type") == "doi"), None)
                txt = " ".join(e.get("text", "") for e in x.get("editorial_contributions") or [])
                add(doi, x.get("identifier"), (x.get("title") or {}).get("title"),
                    [a["name"] for a in (x.get("contributors") or {}).get("authors", [])],
                    x.get("year"), None, [m["code"] for m in x.get("msc") or []], "zbmath", q, txt)
    p = os.path.join(d, "raw_openalex.json")
    if os.path.exists(p):
        for q, ans in json.load(open(p)).items():
            for x in (ans.get("results") or []):
                ii = x.get("abstract_inverted_index") or {}
                txt = " ".join(k for _, k in sorted((i, k) for k, v in ii.items() for i in v))
                src = ((x.get("primary_location") or {}).get("source") or {}).get("display_name")
                add(x.get("doi"), None, x.get("title"),
                    [a["author"]["display_name"] for a in x.get("authorships") or []],
                    x.get("publication_year"), src, None, "openalex", q, txt)
    p = os.path.join(d, "raw_s2.json")
    if os.path.exists(p):
        for q, ans in json.load(open(p)).items():
            for x in (ans.get("data") or []):
                ext = x.get("externalIds") or {}
                doi = ext.get("DOI") or (("10.48550/arxiv." + ext["ArXiv"]) if ext.get("ArXiv") else None)
                add(doi, None, x.get("title"), [a.get("name") for a in x.get("authors") or []],
                    x.get("year"), x.get("venue"), None, "s2", q, x.get("abstract") or "")

KEY = re.compile(r"blocking|projective plane|galois plane|PG\(2|covering number|property B|"
                 r"type \(1|class \[|intersection number|semioval|transversal|polychromatic|evasive",
                 re.I)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for d in args:
        load(d)
    if "--triage" in sys.argv:
        rows = sorted(recs.values(), key=lambda r: (-(len(r["hits"])), int(r["year"] or 0)))
        for r in rows:
            blob = (r["title"] or "") + " " + r["_text"]
            if not KEY.search(blob):
                continue
            print(f"## [{len(r['hits'])}] {r['year']} {r['title']} | {', '.join((r['authors'] or [])[:4])}"
                  f" | doi={r['doi']} zbl={r['zbl']} msc={r['msc']}")
            print("   ", r["_text"][:700].replace("\n", " "))
    else:
        out = []
        for r in recs.values():
            r = dict(r); r.pop("_text")
            r["relevant_keyword"] = bool(KEY.search(r["title"] or ""))
            if r["relevant_keyword"] or "--all" in sys.argv:
                out.append(r)
        out.sort(key=lambda r: (int(r["year"] or 0), r["title"] or ""))
        json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
