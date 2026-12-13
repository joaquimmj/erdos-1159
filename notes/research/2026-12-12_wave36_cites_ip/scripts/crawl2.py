"""Second crawl: depth-2 for the Erdos-Silverman-Stein citers, Semantic Scholar citations of the
older predecessors, and keyword searches (OpenAlex, Semantic Scholar, Crossref).

Writes ../data/crawl2.json. Run: W36_CACHE=<scratch dir> python3 crawl2.py
"""
import json
import os
import urllib.parse as up

import fetch
from crawl import citing, slim, SEL

HERE = os.path.dirname(os.path.abspath(__file__))

ESS_CITERS = ["W2005616548", "W2046223482", "W4237818372", "W4415879046"]  # Furedi 88, Alon-Furedi 89, Jensen-Toft, AGY 26

S2_TITLES = {
    "ESS83": "Intersection properties of families containing sets of nearly the same size",
    "AL85": "Property B(s) and projective planes",
    "Boros88": "PG(2,p^s), p>2 has property B(p+2)",
    "BI93": "Computational investigation of the covering number of finite projective planes with small order",
    "AF89": "Legitimate colorings of projective planes",
    "SS92": "An algorithm for constructing blocking sets for projective planes",
}

KEYWORDS = [
    "covering number projective plane blocking set",
    "property B(s) projective plane",
    "blocking set meeting every line in few points",
    "blocking set bounded number of points on each line projective plane",
    "Erdos Silverman Stein blocking set",
    "blocking set lines intersect at most log q points",
    "two-colouring projective plane lines bounded intersection",
    "set of type (1,n) projective plane",
    "Galois plane blocking set integer programming",
    "simulated annealing blocking set projective plane",
]

KEYTERMS = ["blocking", "property b", "covering number", "projective plane", "galois plane", "transversal",
            "silverman", "pg(2", "finite plane", "hitting set"]


def relevant(w):
    t = ((w.get("title") or "") + " " + (w.get("abstract") or "")).lower()
    return any(k in t for k in KEYTERMS)


def s2_search(q, limit=50):
    url = ("https://api.semanticscholar.org/graph/v1/paper/search?query=" + up.quote(q)
           + f"&limit={limit}&fields=title,year,authors,abstract,externalIds,citationCount")
    d = fetch.get(url, sleep=3)
    return (d or {}).get("data") or []


def s2_cites(pid):
    url = (f"https://api.semanticscholar.org/graph/v1/paper/{pid}/citations"
           "?fields=title,year,authors,externalIds,abstract&limit=500")
    d = fetch.get(url, sleep=3)
    return [c["citingPaper"] for c in ((d or {}).get("data") or [])]


def main():
    out = {"ess_level2": {}, "s2_predecessors": {}, "openalex_search": {}, "s2_search": {}, "crossref_search": {}}
    for wid in ESS_CITERS:
        ws = citing(wid)
        out["ess_level2"][wid] = {"n_total": len(ws), "relevant": [w for w in ws if relevant(w)]}
    for lab, t in S2_TITLES.items():
        hits = s2_search(t, limit=3)
        rec = {"match": None, "citations": []}
        if hits:
            h = hits[0]
            rec["match"] = {"title": h.get("title"), "year": h.get("year"), "paperId": h.get("paperId"),
                            "citationCount": h.get("citationCount")}
            rec["citations"] = [{"title": c.get("title"), "year": c.get("year"),
                                 "authors": [a["name"] for a in c.get("authors", [])],
                                 "ids": c.get("externalIds"), "abstract": c.get("abstract")}
                                for c in s2_cites(h["paperId"])]
        out["s2_predecessors"][lab] = rec
    for q in KEYWORDS:
        d = fetch.get("https://api.openalex.org/works?search=" + up.quote(q) + f"&per-page=50&select={SEL}")
        out["openalex_search"][q] = [slim(w) for w in (d or {}).get("results", [])]
        out["s2_search"][q] = [{"title": h.get("title"), "year": h.get("year"),
                                "authors": [a["name"] for a in h.get("authors", [])],
                                "ids": h.get("externalIds"), "abstract": h.get("abstract")} for h in s2_search(q)]
        c = fetch.get("https://api.crossref.org/works?rows=40&select=DOI,title,author,issued,is-referenced-by-count"
                      "&query.bibliographic=" + up.quote(q))
        out["crossref_search"][q] = [{"doi": i.get("DOI"), "title": (i.get("title") or [None])[0],
                                      "year": ((i.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                                      "authors": [a.get("family") for a in i.get("author", [])]}
                                     for i in ((c or {}).get("message") or {}).get("items", [])]
    with open(os.path.join(HERE, "..", "data", "crawl2.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    for k, v in out["ess_level2"].items():
        print("ESS-L2", k, v["n_total"], len(v["relevant"]))
    for k, v in out["s2_predecessors"].items():
        print("S2", k, v["match"], len(v["citations"]))


if __name__ == "__main__":
    main()
