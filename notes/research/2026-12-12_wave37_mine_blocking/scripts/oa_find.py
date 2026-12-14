"""Find open-access copies of blocking-set papers.

Usage: python3 oa_find.py QUERIES.json OUT.json
QUERIES.json: list of {"key":..., "doi":... (optional), "title":...}.
For each entry: Crossref (title -> DOI if missing), Unpaywall (DOI -> OA locations),
OpenAlex (title search -> OA url), arXiv API (title words).
Writes metadata only (DOIs, URLs, status); no third-party text.
Cache: $W37_CACHE (default ./cache next to this script; not committed).
"""
import hashlib, json, os, subprocess, sys, time, urllib.parse

CACHE = os.environ.get("W37_CACHE", os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache"))
os.makedirs(CACHE, exist_ok=True)
UA = "bibliography-research-script/0.1"
EMAIL = "research@example.org"


def get(url, as_json=True):
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    path = os.path.join(CACHE, key)
    if os.path.exists(path):
        raw = open(path).read()
    else:
        raw = subprocess.run(["curl", "-sL", "-m", "60", "-A", UA, url], capture_output=True, text=True).stdout
        open(path, "w").write(raw)
        time.sleep(1.0)
    if not as_json:
        return raw
    try:
        return json.loads(raw)
    except Exception:
        return None


def crossref(title):
    d = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(title))
    out = []
    for it in (d or {}).get("message", {}).get("items", []):
        out.append({"doi": it.get("DOI"), "title": (it.get("title") or [""])[0],
                    "year": (it.get("issued", {}).get("date-parts") or [[None]])[0][0],
                    "venue": (it.get("container-title") or [""])[0]})
    return out


def unpaywall(doi):
    d = get("https://api.unpaywall.org/v2/%s?email=%s" % (doi, EMAIL))
    if not d or "is_oa" not in d:
        return None
    return {"is_oa": d["is_oa"], "locations": [l.get("url_for_pdf") or l.get("url") for l in d.get("oa_locations", [])]}


def openalex(title):
    d = get("https://api.openalex.org/works?per-page=3&search=" + urllib.parse.quote(title))
    out = []
    for w in (d or {}).get("results", []):
        out.append({"id": w.get("id"), "doi": w.get("doi"), "title": w.get("title"), "year": w.get("publication_year"),
                    "oa_url": (w.get("open_access") or {}).get("oa_url")})
    return out


def arxiv(title):
    q = "+AND+".join("ti:" + urllib.parse.quote(w) for w in title.split()[:6] if len(w) > 3)
    raw = get("http://export.arxiv.org/api/query?max_results=3&search_query=" + q, as_json=False)
    ids = []
    for chunk in raw.split("<entry>")[1:]:
        i = chunk.split("<id>")[1].split("</id>")[0]
        t = " ".join(chunk.split("<title>")[1].split("</title>")[0].split())
        ids.append({"id": i, "title": t})
    return ids


def main():
    qs = json.load(open(sys.argv[1]))
    res = []
    for q in qs:
        r = {"key": q["key"], "title": q["title"]}
        doi = q.get("doi")
        if not doi:
            cr = crossref(q["title"])
            r["crossref"] = cr
            doi = cr[0]["doi"] if cr else None
        r["doi"] = doi
        if doi:
            r["unpaywall"] = unpaywall(doi)
        r["openalex"] = openalex(q["title"])
        r["arxiv"] = arxiv(q["title"])
        res.append(r)
        print(q["key"], doi, (r.get("unpaywall") or {}).get("locations"), [a["id"] for a in r["arxiv"]], flush=True)
    json.dump(res, open(sys.argv[2], "w"), indent=1)


if __name__ == "__main__":
    main()
