"""Depth-1 forward citations (OpenAlex filter=cites:) of the seed works of this sweep.

Usage: W41_CACHE=<scratch dir> python3 crawl_oa.py ../data/oa_forward.json
"""
import json
import sys
import fetch

SEEDS = {
    "Boros88": "W7249243999",
    "AL85": "W7249094792",
    "AL81_PropB_II": "W1980155286",
    "AL87_Combinatorica": "W2296168133",
    "AHL81_extremal_II": "W2044328054",
    "SS80_lackingB_II": "W7249330670",
    "ESS83": "W2101258583",
    "ISW91": "W2605050281",
    "AF89": "W2046223482",
    "BD17": "W2766860801",
}
SEL = "id,display_name,publication_year,doi,authorships,primary_location,cited_by_count,referenced_works_count"


def citers(wid):
    out, cursor = [], "*"
    while cursor:
        d = fetch.get(f"https://api.openalex.org/works?filter=cites:{wid}&per_page=200&cursor={cursor}&select={SEL}")
        if not d:
            break
        out += d.get("results", [])
        cursor = (d.get("meta") or {}).get("next_cursor")
        if not d.get("results"):
            break
    return out


def slim(w):
    src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
    return {"openalex": w["id"].split("/")[-1], "title": w.get("display_name"), "year": w.get("publication_year"),
            "doi": w.get("doi"), "venue": src,
            "authors": [a["author"]["display_name"] for a in w.get("authorships", [])],
            "cited_by_count": w.get("cited_by_count")}


res = {}
for k, wid in SEEDS.items():
    res[k] = {"seed": wid, "citers": [slim(w) for w in citers(wid)]}
    print(k, len(res[k]["citers"]))
json.dump(res, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
