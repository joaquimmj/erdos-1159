"""Independent re-check of the wave-36 claims (check.md).

Re-queries zbMATH Open (by Zbl number), Crossref, OpenAlex, Semantic Scholar and
OpenAlex for the Zenodo DOIs and writes ../data/verify.json (metadata, reviews/abstracts
as returned by the APIs; no full texts).
Run: W36_CACHE=<scratch dir> python3 verify.py
"""
import json
import os
import urllib.parse as up

import fetch

HERE = os.path.dirname(os.path.abspath(__file__))
ZBL = ["0967.90082", "0908.90185", "0521.05004", "0597.05017", "0646.51015", "0741.51013",
       "0776.68114", "1032.51011", "1185.51011", "0728.51009", "0948.51009", "0482.05005"]
DOIS = ["10.1023/A:1026517829321", "10.1007/s00022-003-1702-2", "10.1007/s10623-007-9149-3",
        "10.1007/BF01788662", "10.1023/A:1005169032357", "10.1002/jcd.21527",
        "10.26493/2590-9770.1803.58a", "10.1007/s00022-023-00702-5", "10.1002/jcd.21995",
        "10.1007/BF01864160", "10.1002/9781118032497.ch15", "10.1006/ffta.1996.0176",
        "10.13140/rg.2.2.10886.73283"]
ZENODO = ["10.5281/zenodo.24803087", "10.5281/zenodo.24803080", "10.5281/zenodo.24732985",
          "10.5281/zenodo.24762576", "10.5281/zenodo.24887307", "10.5281/zenodo.24931440",
          "10.5281/zenodo.24917172"]


def zb(an):
    d = fetch.get("https://api.zbmath.org/v1/document/_search?results_per_page=5&search_string="
                  + up.quote("an:" + an))
    if not d or not d.get("result"):
        return None
    r = d["result"][0]
    return {"zbl": r.get("identifier"), "title": r["title"]["title"], "year": r.get("year"),
            "authors": [a["name"] for a in r["contributors"]["authors"]],
            "source": r["source"]["source"], "keywords": r.get("keywords"),
            "doi": [l["identifier"] for l in r.get("links", []) if l.get("type") == "doi"],
            "review": [(e.get("reviewer") or {}).get("name") for e in r.get("editorial_contributions", [])],
            "review_text": [e.get("text") for e in r.get("editorial_contributions", [])],
            "states": r.get("states"), "n_refs": len(r.get("references") or []),
            "refs": [x.get("text") for x in (r.get("references") or [])]}


def cr(doi):
    d = fetch.get("https://api.crossref.org/works/" + up.quote(doi))
    if not d or "message" not in d:
        return None
    m = d["message"]
    return {"title": m.get("title"), "authors": [(a.get("given", "") + " " + a.get("family", "")).strip()
                                                 for a in m.get("author", [])],
            "year": (m.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "container": m.get("container-title"), "volume": m.get("volume"), "page": m.get("page"),
            "is_ref_by": m.get("is-referenced-by-count"), "n_refs": m.get("references-count"),
            "has_abstract": "abstract" in m,
            "refs": [r.get("unstructured") or r.get("article-title") or r.get("DOI") for r in m.get("reference", [])]}


def oa(doi):
    d = fetch.get("https://api.openalex.org/works/doi:" + doi
                  + "?select=id,display_name,publication_year,cited_by_count,authorships,abstract_inverted_index")
    if not d or "id" not in d:
        return None
    ab = None
    if d.get("abstract_inverted_index"):
        pos = {}
        for w, ps in d["abstract_inverted_index"].items():
            for p in ps:
                pos[p] = w
        ab = " ".join(pos[i] for i in sorted(pos))
    wid = d["id"].rsplit("/", 1)[-1]
    citers = None
    if d.get("cited_by_count", 0) <= 50:
        c = fetch.get("https://api.openalex.org/works?per-page=50&filter=cites:" + wid
                      + "&select=id,display_name,publication_year,doi")
        citers = [(x["display_name"], x["publication_year"], x.get("doi")) for x in (c or {}).get("results", [])]
    return {"id": wid, "title": d["display_name"], "year": d["publication_year"],
            "authors": [a["author"]["display_name"] for a in d.get("authorships", [])],
            "cited_by_count": d.get("cited_by_count"), "abstract": ab, "citers": citers}


def s2(doi):
    d = fetch.get("https://api.semanticscholar.org/graph/v1/paper/DOI:" + doi
                  + "?fields=title,year,authors,abstract,citationCount", sleep=3)
    if not d or "title" not in d:
        return d
    c = fetch.get("https://api.semanticscholar.org/graph/v1/paper/DOI:" + doi
                  + "/citations?fields=title,year&limit=100", sleep=3)
    d["citers"] = [(x["citingPaper"].get("title"), x["citingPaper"].get("year"))
                   for x in (c or {}).get("data", [])]
    return d


def zen(doi):
    # zenodo.org and api.datacite.org are not reachable here; OpenAlex indexes the DataCite DOIs.
    return oa(doi)


def main():
    out = {"zbmath": {z: zb(z) for z in ZBL}}
    out["crossref"] = {d: cr(d) for d in DOIS}
    out["openalex"] = {d: oa(d) for d in DOIS}
    out["s2"] = {d: s2(d) for d in DOIS[:3]}
    out["zenodo"] = {d: zen(d) for d in ZENODO}
    with open(os.path.join(HERE, "..", "data", "verify.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
