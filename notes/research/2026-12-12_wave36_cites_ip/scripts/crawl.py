"""Citation crawl around Illes-Pisinger 2001 and its predecessors (OpenAlex + Semantic Scholar).

Writes ../data/crawl_openalex.json and ../data/crawl_s2.json (metadata and abstracts only).
Run: W36_CACHE=<scratch dir> python3 crawl.py
"""
import json
import os
import urllib.parse as up

import fetch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")

# seed label -> OpenAlex id
SEEDS = {
    "IP01": "W2130964243",          # Illes-Pisinger, J. Heuristics 2001
    "BI93": "W2559872112",          # Beres-Illes 1993 (Hungarian)
    "ESS83": "W2101258583",         # Erdos-Silverman-Stein, Ars Combin. 15 (1983)
    "AL85": "W7249094792",          # Abbott-Liu, Property B(s) and projective planes
    "Boros88": "W7249243999",       # Boros, PG(2,p^3), p>2 has property B(p+2)
    "ISW91": "W2605050281",         # Illes-Szonyi-Wettl 1991
    "GSW03": "W158588660",          # Gacs-Szonyi-Weiner, spectrum (cites IP01)
    "GS08": "W2074069969",          # Gacs-Szonyi, random constructions (cites IP01)
}
SEL = "id,doi,title,publication_year,authorships,abstract_inverted_index,cited_by_count,primary_location"


def abstract(inv):
    if not inv:
        return None
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return " ".join(pos[i] for i in sorted(pos))


def slim(w):
    loc = (w.get("primary_location") or {}).get("source") or {}
    return {
        "openalex": w["id"].rsplit("/", 1)[-1],
        "doi": w.get("doi"),
        "title": w.get("title"),
        "year": w.get("publication_year"),
        "authors": [a["author"]["display_name"] for a in w.get("authorships", [])],
        "venue": loc.get("display_name"),
        "cited_by_count": w.get("cited_by_count"),
        "abstract": abstract(w.get("abstract_inverted_index")),
    }


def citing(wid):
    res, cursor = [], "*"
    while cursor:
        url = (f"https://api.openalex.org/works?filter=cites:{wid}&per-page=200&cursor={up.quote(cursor)}"
               f"&select={SEL}")
        d = fetch.get(url)
        if not d:
            break
        res += [slim(w) for w in d["results"]]
        cursor = d["meta"].get("next_cursor")
        if not d["results"]:
            break
    return res


def s2_citing(doi):
    url = (f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}/citations"
           "?fields=title,year,authors,externalIds,abstract&limit=500")
    d = fetch.get(url, sleep=3)
    if not d or "data" not in d:
        return None
    return [{"title": c["citingPaper"].get("title"), "year": c["citingPaper"].get("year"),
             "authors": [a["name"] for a in c["citingPaper"].get("authors", [])],
             "ids": c["citingPaper"].get("externalIds"), "abstract": c["citingPaper"].get("abstract")}
            for c in d["data"]]


def main():
    out = {"seeds": SEEDS, "level1": {}, "level2": {}}
    for lab, wid in SEEDS.items():
        out["level1"][lab] = citing(wid)
    # depth 2 from IP01: works citing the works that cite IP01
    for w in out["level1"]["IP01"]:
        out["level2"][w["openalex"]] = citing(w["openalex"])
    with open(os.path.join(OUT, "crawl_openalex.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    s2 = {}
    for doi in ["10.1023/A:1026517829321", "10.1007/s10623-007-9149-3", "10.1007/s00022-003-1702-2"]:
        s2[doi] = s2_citing(doi)
    with open(os.path.join(OUT, "crawl_s2.json"), "w") as f:
        json.dump(s2, f, indent=1, ensure_ascii=False)
    for lab, ws in out["level1"].items():
        print(lab, len(ws))
    for k, ws in out["level2"].items():
        print("L2", k, len(ws))
    for k, v in s2.items():
        print("S2", k, None if v is None else len(v))


if __name__ == "__main__":
    main()
