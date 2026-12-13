"""Second batch for check.md: ESS83 citers (OpenAlex), Abbott-Liu property-B(s) papers (zbMATH),
and spot searches for status-changing results on Erdos #1159. Writes ../data/verify2.json.
Run: W36_CACHE=<scratch dir> python3 verify2.py
"""
import json
import os
import urllib.parse as up

import fetch

HERE = os.path.dirname(os.path.abspath(__file__))
ZQ = {"AL_propB": "au:Abbott & au:Liu & ti:property B",
      "AL_m4": "au:Abbott & au:Liu & py:1988",
      "kw_propBs_plane": "ti:property & ti:projective plane",
      "kw_blocking_bounded": "ut:blocking set & ut:intersection numbers & py:2001-2026"}
OAQ = ["Erdős problem 1159", "blocking set every line bounded number of points projective plane",
       "property B(s) projective plane", "covering number projective plane blocking set",
       "blocking set at most constant points on every line projective plane"]


def main():
    out = {}
    ess = fetch.get("https://api.openalex.org/works?search=" + up.quote(
        "Intersection properties of families containing sets of nearly the same size")
        + "&select=id,display_name,publication_year,cited_by_count")
    out["ess_search"] = ess.get("results", [])[:3] if ess else None
    if ess and ess.get("results"):
        wid = ess["results"][0]["id"].rsplit("/", 1)[-1]
        c = fetch.get("https://api.openalex.org/works?per-page=50&filter=cites:" + wid
                      + "&select=id,display_name,publication_year,doi")
        out["ess_citers"] = [(x["display_name"], x["publication_year"], x.get("doi")) for x in (c or {}).get("results", [])]
    out["zbmath"] = {}
    for k, q in ZQ.items():
        d = fetch.get("https://api.zbmath.org/v1/document/_search?results_per_page=50&search_string=" + up.quote(q))
        out["zbmath"][k] = [{"zbl": r.get("identifier"), "title": r["title"]["title"], "year": r.get("year"),
                             "authors": [a["name"] for a in r["contributors"]["authors"]],
                             "source": r["source"]["source"],
                             "review": [(e.get("text") or "")[:1200] for e in r.get("editorial_contributions", [])]}
                            for r in (d or {}).get("result", [])]
    out["openalex_search"] = {}
    for q in OAQ:
        d = fetch.get("https://api.openalex.org/works?per-page=25&search=" + up.quote(q)
                      + "&filter=from_publication_date:2001-01-01&select=id,display_name,publication_year,doi")
        out["openalex_search"][q] = [(x["display_name"], x["publication_year"], x.get("doi"))
                                     for x in (d or {}).get("results", [])]
    d = fetch.get("https://export.arxiv.org/api/query?max_results=50&search_query="
                  + up.quote('all:"blocking set" AND all:Erdos'))
    out["arxiv_note"] = "arXiv API returns Atom XML; see check.md" if d is None else d
    with open(os.path.join(HERE, "..", "data", "verify2.json"), "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
