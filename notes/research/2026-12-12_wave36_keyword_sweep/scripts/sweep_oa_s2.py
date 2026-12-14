#!/usr/bin/env python3
"""Run only the OpenAlex and Semantic Scholar parts of sweep.py (same query lists).
Usage: python3 sweep_oa_s2.py OUTDIR [oa|s2|both]"""
import json, sys, time, urllib.parse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sweep as S

OUT = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else "both"
if which in ("oa", "both"):
    oa = {}
    for q in S.OA:
        u = ("https://api.openalex.org/works?search=" + urllib.parse.quote(q)
             + "&per-page=50&select=id,doi,title,publication_year,authorships,"
               "primary_location,abstract_inverted_index,cited_by_count")
        oa[q] = S.get(u); time.sleep(1)
        print("oa", q, (oa[q].get("meta") or {}).get("count"), flush=True)
    json.dump(oa, open(f"{OUT}/raw_openalex.json", "w"))
if which in ("s2", "both"):
    s2 = {}
    for q in S.S2:
        u = ("https://api.semanticscholar.org/graph/v1/paper/search?query=" + urllib.parse.quote(q)
             + "&limit=50&fields=title,year,authors,abstract,externalIds,venue")
        for k in range(6):
            s2[q] = S.get(u)
            if "data" in s2[q] or s2[q].get("total") == 0:
                break
            time.sleep(10)
        time.sleep(4)
        print("s2", q, s2[q].get("total"), flush=True)
        json.dump(s2, open(f"{OUT}/raw_s2.json", "w"))  # written after every query
