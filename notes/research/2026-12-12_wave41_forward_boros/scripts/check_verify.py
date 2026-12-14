"""Independent re-check of the wave-41 memo claims (see ../check.md).

Re-queries OpenAlex (seed metadata and cites: counts), zbMATH Open (an: lookups, review text, author codes),
Crossref (DOI metadata and open reference lists of Illes-Pisinger 2001 and Gacs-Szonyi 2008) and the arXiv API.
Prints a plain-text log; stores nothing.  Semantic Scholar is rate limited and is queried only with --s2.

Usage: python3 check_verify.py [--s2]
"""
import json
import sys
import time
import urllib.parse as up
import urllib.request as ur


def get(url, sleep=1.0, raw=False):
    req = ur.Request(url, headers={"User-Agent": "literature-check/1.0"})
    for attempt in range(4):
        time.sleep(sleep * (1 + 4 * attempt))
        try:
            with ur.urlopen(req, timeout=60) as r:
                b = r.read().decode("utf-8", "replace")
            return b if raw else json.loads(b)
        except ur.HTTPError as e:
            if e.code != 429 or attempt == 3:
                raise


SEEDS = {"Boros88": "W7249243999", "AL85": "W7249094792", "AL81": "W1980155286", "AL87": "W2296168133",
         "AHL81": "W2044328054", "SS80": "W7249330670", "ESS83": "W2101258583", "ISW91": "W2605050281",
         "AF89": "W2046223482", "BD17": "W2766860801"}
ZBL = ["0646.51015", "0597.05017", "0521.05004", "0807.51010", "0849.51005", "0472.51006", "0638.51013"]
DOIS = ["10.1090/STML/073", "10.1017/s1446788700032699", "10.1137/21m1421015", "10.1007/s00373-015-1624-4",
        "10.1007/s00454-023-00622-w", "10.1016/j.ffa.2022.102149", "10.1201/9781315120072-6",
        "10.1201/9781315120072-7", "10.1016/0012-365x(81)90213-2"]
REFLISTS = ["10.1023/a:1026517829321", "10.1007/s10623-007-9149-3"]
ARXIV = "2611.40105,1805.02026,2008.00775,1402.5113,1206.0317,2209.03064,2610.41357,2605.23644"

for k, w in SEEDS.items():
    m = get(f"https://api.openalex.org/works/{w}?select=display_name,publication_year,doi")
    c = get(f"https://api.openalex.org/works?filter=cites:{w}&per-page=100&select=id,display_name,publication_year")
    print(k, w, m["publication_year"], m["display_name"][:70], "| citers:", c["meta"]["count"])
    for r in c["results"]:
        print("    ", r["id"].split("/")[-1], r["publication_year"], (r["display_name"] or "")[:90])

for q in ["has property B(p+2)", "Property B(s) and projective planes"]:
    d = get("https://api.openalex.org/works?per-page=50&filter=fulltext.search:" + up.quote('"' + q + '"')
            + "&select=id,display_name,publication_year")
    print("fulltext", q, [(r["id"].split("/")[-1], r["publication_year"]) for r in d["results"]])

for z in ZBL:
    d = get(f"https://api.zbmath.org/v1/document/_search?search_string=an:{z}&results_per_page=3", sleep=1.5)
    for r in (d.get("result") or [])[:1]:
        rev = " ".join((e.get("text") or "") for e in (r.get("editorial_contributions") or []))
        au = [(a.get("name"), a.get("codes")) for a in r["contributors"]["authors"]]
        print("zbl", z, r["year"], r["title"]["title"], au, "| review chars:", len(rev.strip()))

for d0 in DOIS:
    m = get("https://api.crossref.org/works/" + d0)["message"]
    print("doi", d0, m.get("title"), [a.get("family") for a in m.get("author", [])],
          m.get("issued", {}).get("date-parts"))

for d0 in REFLISTS:
    m = get("https://api.crossref.org/works/" + d0)["message"]
    hits = [r.get("unstructured", "")[:120] for r in m.get("reference", [])
            if any(s in json.dumps(r) for s in ("Boros", "Abbott"))]
    print("refs", d0, hits)

x = get("https://export.arxiv.org/api/query?max_results=20&id_list=" + ARXIV, raw=True)
for e in x.split("<entry>")[1:]:
    t = " ".join(e.split("<title>")[1].split("</title>")[0].split())
    print("arXiv", e.split("<id>")[1].split("</id>")[0], t[:90])

if "--s2" in sys.argv:
    for pid in ["0063e69300bfeaee787dc2992d39b4f80afb8b00", "1e32eb07ad23b4928d9b226a5eef1e5a077febfd",
                "9b953d49e668bbed12df0ec51bb88821a6787e4e"]:
        d = get(f"https://api.semanticscholar.org/graph/v1/paper/{pid}/citations?fields=title,year&limit=100", sleep=5)
        print("s2", pid, len(d.get("data", [])))
