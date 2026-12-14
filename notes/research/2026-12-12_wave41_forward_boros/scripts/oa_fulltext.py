"""OpenAlex full-text search (filter=fulltext.search) for citation strings of the seeds that
OpenAlex does not link (Boros 1988, Abbott-Liu 1985, ESS 1983 Ars Combin. papers have no DOI).

Usage: W41_CACHE=<scratch dir> python3 oa_fulltext.py ../data/oa_fulltext.json
"""
import json
import sys
import urllib.parse as up
import fetch

Q = ["has property B(p+2)", "Property B(s) and projective planes", "property B(s)",
     "Intersection properties of families containing sets of nearly the same size",
     "covering number of Galois-planes", "covering number of finite projective planes",
     "maximal strong representative systems", "legitimate colorings of projective planes",
     "blocking set with at most", "blocking sets with few points on each line"]
out = {}
for q in Q:
    d = fetch.get("https://api.openalex.org/works?per_page=100&filter=fulltext.search:" + up.quote('"' + q + '"')
                  + "&select=id,display_name,publication_year,doi,authorships")
    out[q] = [{"openalex": w["id"].split("/")[-1], "title": w["display_name"], "year": w["publication_year"],
               "doi": w.get("doi"), "authors": [a["author"]["display_name"] for a in w["authorships"][:5]]}
              for w in (d or {}).get("results", [])]
    print(q, len(out[q]), (d or {}).get("meta", {}).get("count"))
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
