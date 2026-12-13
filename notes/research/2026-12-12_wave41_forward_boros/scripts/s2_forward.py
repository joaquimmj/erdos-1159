"""Semantic Scholar: match the seed works by title (or DOI) and list their citations (depth 1).

Usage: W41_CACHE=<scratch dir> python3 s2_forward.py ../data/s2_forward.json
Unauthenticated API: about 1 request per 3 s; 429 answers are retried by fetch.get.
"""
import json
import sys
import urllib.parse as up
import fetch

SEEDS = {
    "Boros88": "PG(2,p^s), p>2 has property B(p+2)",
    "AL85": "Property B(s) and projective planes",
    "AL81_PropB_II": "On property B(s), II",
    "AL79_PropB": "On property B(s)",
    "AL87_Combinatorica": "On a problem of Erdős concerning property B",
    "ESS83": "Intersection properties of families containing sets of nearly the same size",
    "ISW91": "Blocking sets and maximal strong representative systems in finite projective planes",
    "AF89": "DOI:10.1007/BF01788662",
    "BD17": "Compressão de Entropia e Colorações Legítimas em Planos Projetivos",
    "SS92": "A blocking set algorithm",
}
F = "title,year,authors,externalIds,venue"
out = {}
for k, q in SEEDS.items():
    if q.startswith("DOI:"):
        m = fetch.get(f"https://api.semanticscholar.org/graph/v1/paper/{q}?fields={F}", sleep=3)
    else:
        r = fetch.get("https://api.semanticscholar.org/graph/v1/paper/search/match?query=" + up.quote(q) + f"&fields={F}", sleep=3)
        m = (r or {}).get("data", [None])[0] if r else None
    cites = []
    if m and m.get("paperId"):
        c = fetch.get(f"https://api.semanticscholar.org/graph/v1/paper/{m['paperId']}/citations?fields={F},abstract&limit=500", sleep=3)
        cites = [x["citingPaper"] for x in (c or {}).get("data", [])]
    out[k] = {"query": q, "match": m, "citations": cites}
    print(k, (m or {}).get("title"), (m or {}).get("year"), len(cites))
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
