"""Keyword queries on zbMATH Open, OpenAlex, Crossref and the arXiv API (metadata only).

Usage: W41_CACHE=<scratch dir> python3 keywords.py ../data/keywords.json
"""
import json
import re
import subprocess
import sys
import time
import urllib.parse as up
import fetch

ZB = [  # zbMATH: free text first, classification last (a query that starts with cc: returns nothing)
    "blocking arc", "blocking arcs", "blocking (k,n)-arc", "(k,n)-arc blocking set", "arc without external lines",
    "arcs with no external line", "blocking set & bounded intersection", "blocking set & intersection numbers & cc:51E21",
    "blocking set & each line & at most & cc:51E21", "property B(s)", "property B & projective plane",
    "Erdős & blocking set & cc:51E21", "Erdős & projective plane & blocking", "covering number & projective plane",
    "sets of type (1,n)", "type (1,n) & projective plane", "minimal blocking set & small intersection",
    "blocking set & few points on each line", "line intersection & blocking set & cc:51E21",
    "(k,n)-arc & complete & external lines & cc:51E21", "blocking semioval", "k-arc & blocking & cc:05B25",
]
OA = [
    "blocking set bounded intersection with lines", "blocking arc projective plane", "blocking (k,n)-arc",
    "(k,n)-arc without external lines projective plane", "arcs with no external lines blocking",
    "Erdős problem projective plane blocking set few points on each line",
    "blocking set meets every line in at most a constant number of points",
    "property B(s) projective plane", "set of type (1,n) projective plane blocking",
    "two-sided bounds on line intersections projective plane", "blocking set small maximum line intersection",
    "complete (k,n)-arc no external line PG(2,q)", "minimal blocking set with few points on each line",
]
CR = [
    "blocking arc projective plane", "blocking (k,n)-arcs", "arcs without external lines projective plane",
    "blocking set bounded intersection lines projective plane", "property B(s) projective planes",
    "Erdos problem blocking set projective plane few points on each line",
]
AX = [
    'all:"blocking arc"', 'all:"blocking arcs"', 'all:"blocking set" AND all:"bounded intersection"',
    'all:"blocking set" AND all:"few points"', 'all:"(k,n)-arc" AND all:blocking',
    'all:"no external line" AND all:arc', 'all:"external lines" AND all:"(k,n)-arcs"',
    'all:Erdos AND all:"blocking set" AND all:"projective plane"', 'all:"property B" AND all:"projective plane"',
    'abs:"blocking set" AND abs:"each line" AND abs:"at most"',
]


def zb(q):
    d = fetch.get("https://api.zbmath.org/v1/document/_search?results_per_page=100&search_string=" + up.quote(q), sleep=1.5)
    res = (d or {}).get("result") or []
    return [{"zbl": r.get("identifier"), "title": (r.get("title") or {}).get("title"), "year": r.get("year"),
             "authors": [a["name"] for a in (r.get("contributors") or {}).get("authors", [])],
             "source": [s.get("source") for s in (r.get("source") or {}).get("series", [])] or (r.get("source") or {}).get("source"),
             "msc": [m.get("code") for m in r.get("msc", [])],
             "doi": [l.get("identifier") for l in r.get("links", []) if l.get("type") == "doi"],
             "review": [(e.get("text") or "")[:1500] for e in r.get("editorial_contributions", [])]} for r in res]


def oa(q):
    d = fetch.get("https://api.openalex.org/works?per_page=50&search=" + up.quote(q)
                  + "&select=id,display_name,publication_year,doi,authorships,cited_by_count")
    return [{"openalex": w["id"].split("/")[-1], "title": w["display_name"], "year": w["publication_year"],
             "doi": w.get("doi"), "authors": [a["author"]["display_name"] for a in w["authorships"][:6]]}
            for w in (d or {}).get("results", [])]


def cr(q):
    d = fetch.get("https://api.crossref.org/works?rows=40&query=" + up.quote(q)
                  + "&select=DOI,title,author,issued,container-title")
    out = []
    for it in ((d or {}).get("message") or {}).get("items", []):
        out.append({"doi": it.get("DOI"), "title": (it.get("title") or [""])[0],
                    "year": ((it.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                    "venue": (it.get("container-title") or [""])[0],
                    "authors": [((a.get("given") or "") + " " + (a.get("family") or "")).strip() for a in it.get("author", [])][:6]})
    return out


def ax(q):
    url = "https://export.arxiv.org/api/query?max_results=60&search_query=" + up.quote(q)
    for _ in range(4):
        t = subprocess.run(["curl", "-s", "-m", "60", url], capture_output=True, text=True).stdout
        if "<feed" in t:
            break
        time.sleep(10)
    time.sleep(4)
    ents = re.findall(r"<entry>(.*?)</entry>", t, re.S)
    out = []
    for e in ents:
        out.append({"id": re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1),
                    "title": " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split()),
                    "summary": " ".join(re.search(r"<summary>(.*?)</summary>", e, re.S).group(1).split())[:1200]})
    return out


res = {"zbmath": {q: zb(q) for q in ZB}}
res["openalex"] = {q: oa(q) for q in OA}
res["crossref"] = {q: cr(q) for q in CR}
res["arxiv"] = {q: ax(q) for q in AX}
for k, v in res.items():
    print(k, {q: len(x) for q, x in v.items()})
json.dump(res, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
