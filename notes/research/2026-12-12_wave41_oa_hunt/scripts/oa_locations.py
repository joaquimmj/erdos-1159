"""Collect open-access location metadata (no full texts) for the wave-41 target papers.

Sources: Unpaywall (generic placeholder e-mail), OpenAlex `locations`, Semantic Scholar `openAccessPdf`,
zbMATH Open (reviews). Output: ../data/oa_locations.json (metadata only).
Cache directory: $W41_CACHE (default ./cache next to this script; not committed).
Run: python3 -I scripts/oa_locations.py
"""
import hashlib, json, os, subprocess, time, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("W41_CACHE", os.path.join(HERE, "cache"))
os.makedirs(CACHE, exist_ok=True)
EMAIL = "research@example.org"

TARGETS = {
    "IP01": "10.1023/A:1026517829321",
    "SGW03": "10.1007/s00022-003-1702-2",
    "GS08": "10.1007/s10623-007-9149-3",
    "BST05": "10.1016/j.disc.2004.12.015",
    "Kahn94": "10.1090/S0894-0347-1994-1224593-5",
}
ZB_TITLES = {"BST05": 'ti:"defining sets for projective planes"',
             "Kahn94": 'ti:"problem of Erdos and Lovasz II"'}


def get(url, sleep=2.0):
    p = os.path.join(CACHE, hashlib.sha256(url.encode()).hexdigest()[:24] + ".json")
    if os.path.exists(p):
        return json.load(open(p))
    for a in range(5):
        out = subprocess.run(["curl", "-s", "-m", "40", url], capture_output=True, text=True).stdout
        try:
            d = json.loads(out)
        except Exception:
            time.sleep(10 * (a + 1)); continue
        json.dump(d, open(p, "w")); time.sleep(sleep); return d
    return None


res = {}
for k, doi in TARGETS.items():
    r = {"doi": doi}
    u = get(f"https://api.unpaywall.org/v2/{doi}?email={EMAIL}") or {}
    r["unpaywall"] = {"is_oa": u.get("is_oa"), "oa_status": u.get("oa_status"),
                      "locations": [{x: l.get(x) for x in ("url", "url_for_pdf", "host_type", "version")}
                                    for l in u.get("oa_locations") or []]}
    o = get(f"https://api.openalex.org/works/doi:{doi}?select=id,open_access,locations") or {}
    r["openalex"] = {"id": o.get("id"), "open_access": o.get("open_access"),
                     "locations": [{"landing": l.get("landing_page_url"), "pdf": l.get("pdf_url"),
                                    "source": (l.get("source") or {}).get("display_name"),
                                    "version": l.get("version")} for l in o.get("locations") or []]}
    s = get(f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}?fields=title,openAccessPdf,isOpenAccess,citationCount") or {}
    r["s2"] = {"title": s.get("title"), "isOpenAccess": s.get("isOpenAccess"),
               "openAccessPdf": (s.get("openAccessPdf") or {}).get("url"), "citationCount": s.get("citationCount")}
    if k in ZB_TITLES:
        q = urllib.parse.urlencode({"search_string": ZB_TITLES[k], "results_per_page": 10})
        z = get(f"https://api.zbmath.org/v1/document/_search?{q}") or {}
        r["zbmath"] = [{"id": d.get("id"), "zbl": d.get("identifier"), "title": d.get("title", {}).get("title"),
                        "keywords": d.get("keywords"),
                        "review": [e.get("text") for e in d.get("editorial_contributions", [])]}
                       for d in z.get("result") or []]
    res[k] = r
json.dump(res, open(os.path.join(HERE, "..", "data", "oa_locations.json"), "w"), indent=1, ensure_ascii=False)
print("wrote data/oa_locations.json")
