"""Print zbMATH Open reviews for a list of titles (for reading only; nothing third-party is written
into the repository).  Usage: python3 zb_reviews.py TITLES.txt [OUT_META.json]
TITLES.txt: one title (or title fragment) per line.  OUT_META.json (optional): zbMATH id, source,
year per title -- bibliographic metadata only.
Cache: $W37_CACHE (default ./cache next to this script; not committed).
"""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oa_find import get

meta = []
for line in open(sys.argv[1]):
    t = line.strip()
    if not t:
        continue
    url = ("https://api.zbmath.org/v1/document/_search?results_per_page=3&page=0&search_string="
           + urllib.parse.quote('ti:"%s"' % t))
    d = get(url) or {}
    res = d.get("result") or []
    print("=" * 100)
    print("QUERY:", t, "| hits:", len(res))
    for r in res[:2]:
        title = (r.get("title") or {}).get("title")
        src = r.get("source", {}).get("source") if isinstance(r.get("source"), dict) else r.get("source")
        print("TITLE:", title, "|", src, "| zbl id", r.get("id"))
        for c in r.get("editorial_contributions", []):
            print("REVIEW:", " ".join((c.get("text") or "").split())[:2500])
        meta.append({"query": t, "zbmath_id": r.get("id"), "title": title, "source": src})
if len(sys.argv) > 2:
    json.dump(meta, open(sys.argv[2], "w"), indent=1)
