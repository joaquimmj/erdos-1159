"""zbMATH Open lookups: review/summary texts and references for the key papers.

Writes ../data/zbmath.json (metadata + review text as returned by the open API; reviews
may be withheld for licensing reasons).
Run: W36_CACHE=<scratch dir> python3 zbmath.py
"""
import json
import os
import urllib.parse as up

import fetch

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.zbmath.org/v1/document/_search?results_per_page=100&search_string="

QUERIES = {
    "IP01": "ti:covering number Galois-planes",
    "BI93": "au:Illes & py:1993",
    "ESS83": "au:Erdos & au:Silverman & au:Stein",
    "AL85": "au:Abbott & au:Liu & ti:Property B",
    "Boros88": "au:Boros & ti:property B",
    "ISW91": "au:Illes & au:Szonyi & au:Wettl",
    "GSW03": "ti:spectrum minimal blocking sets & au:Gacs",
    "GS08": "ti:Random constructions and density results",
    "AF89": "ti:Legitimate colorings of projective planes",
    "SS92": "au:Silverman & au:Stein & py:1992",
    "kw_covering_number_plane": "ut:covering number & ut:projective plane",
    "kw_propertyB_plane": "any:property B(s)",
    "kw_propB_proj": "ti:property B & ti:projective",
    "kw_illes_all": "au:Illes, Tibor",
    "kw_metszesszam": "any:metszesszam",
}


def text_of(doc):
    out = []
    for ec in doc.get("editorial_contributions", []):
        out.append({"type": ec.get("contribution_type"), "reviewer": (ec.get("reviewer") or {}).get("name"),
                    "text": ec.get("text")})
    return out


def slim(doc):
    return {
        "zbl": doc.get("identifier"), "id": doc.get("id"), "year": doc.get("year"),
        "title": (doc.get("title") or {}).get("title"),
        "authors": [a["name"] for a in (doc.get("contributors") or {}).get("authors", [])],
        "source": (doc.get("source") or {}).get("source"),
        "keywords": doc.get("keywords"),
        "msc": [m["code"] for m in doc.get("msc", [])],
        "links": [l.get("identifier") for l in doc.get("links", [])],
        "review": text_of(doc),
        "n_refs": len(doc.get("references") or []),
        "references": [r.get("text") for r in (doc.get("references") or [])],
    }


def main():
    out = {}
    for lab, q in QUERIES.items():
        d = fetch.get(API + up.quote(q), sleep=1.5)
        out[lab] = {"query": q, "results": [slim(x) for x in ((d or {}).get("result") or [])]}
        print(lab, len(out[lab]["results"]))
    with open(os.path.join(HERE, "..", "data", "zbmath.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
