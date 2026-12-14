#!/usr/bin/env python3
"""Keyword sweep over zbMATH Open, OpenAlex and Semantic Scholar (wave 36).

Usage: python3 sweep.py OUTDIR
Writes OUTDIR/raw_<source>.json (full API answers, kept in local scratch, not committed)
and prints nothing else. Metadata extraction for the repo: extract.py.
Standard library only. Sleeps between calls to respect rate limits.
"""
import json, sys, time, urllib.parse, urllib.request, urllib.error, os

OUT = sys.argv[1] if __name__ == "__main__" else None
if OUT: os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "lit-sweep/0.1 (research script)"}

def get(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:  # zbMATH answers "no results" with 404 + JSON body
                try:
                    return json.load(e)
                except Exception:
                    return {"result": [], "status": {"nr_total_results": 0}}
            time.sleep(5 * (k + 1))
            err = str(e)
        except Exception as e:  # timeouts etc.
            time.sleep(5 * (k + 1))
            err = str(e)
    return {"error": err, "url": url}

# zbMATH query language: ti:, ab:, cc:, any free text; '&' and '|'.
ZB = [
    '"covering number" & (cc:51E21 | cc:51E15 | cc:05B25)',
    '"covering number" & "projective plane"',
    '"covering number" & "Galois plane"',
    '"points on every line" & cc:51E21',
    '"at most" & "points on each line" & cc:51E21',
    '"type (1,n)" & cc:51E21',
    '"sets of type" & cc:51E21',
    '"sets of class" & (cc:51E21 | cc:51E15 | cc:05B25)',
    '"of class [1"',
    'Erdős & Silverman & "projective plane"',
    'Erdős & cc:51E21',
    '"transversal" & "projective plane" & bounded',
    'transversal & cc:51E21',
    '"blocking arc" & cc:51E21',
    '"blocking arcs"',
    '"(k,n)-arc" & blocking',
    'arc & "blocking set" & cc:51E21',
    '"property B" & "projective plane"',
    'polychromatic & "projective plane"',
    '"hitting set" & lines & "finite field"',
    'evasive & "finite field" & lines',
    '"line intersection" & cc:51E21',
    '"intersection numbers" & cc:51E21',
    '"small intersection" & cc:51E21',
    '"minimum" & "maximum" & intersection & cc:51E21',
    'Illés & Pisinger',
    'Béres & Illés',
    '"simulated annealing" & cc:51E21',
    '"integer programming" & cc:51E21',
    'heuristic & cc:51E21',
    '"two-coloring" & cc:51E21',
    'coloring & cc:51E21',
    '"double blocking" & cc:51E21 & "intersection"',
    '"few points" & lines & cc:51E21',
    '"Erdős problem" & "blocking"',
    'Erdős & "blocking set" & "projective plane"',
    '"blocking semioval"',
    '"type (1," & cc:51E21',
    '"covering number" & "blocking set"',
    '"every line" & "at most" & cc:51E21',
    'transversal & lines & "at most" & cc:05B25',
    '"multiple blocking" & cc:51E21',
    '"random" & cc:51E21',
]

OA = [
    '"covering number" projective plane',
    '"covering number" Galois plane',
    'blocking set at most points on every line',
    'blocking set bounded line intersection projective plane',
    'sets of type (1,n) projective plane',
    'sets of class [1,n] projective plane',
    'Erdős Silverman blocking set projective plane',
    'Erdős Silverman Stein',
    'transversal projective plane bounded intersection',
    'line intersection bounded blocking set',
    '(k,n)-arc blocking set',
    'blocking arcs projective plane',
    'Erdős problem 1159',
    'property B projective plane multiplicity',
    'polychromatic coloring projective plane',
    'hitting set lines evasive finite field',
    'blocking set projective plane each line meets at most',
    'minimal blocking set small line intersections',
    'Illés Pisinger blocking set',
    'blocking sets heuristic simulated annealing projective plane',
    'shallow blocking set',
    'blocking set maximum line multiplicity',
    'blocking semioval type (1,m+1,n+1)',
    'covering number finite projective planes Erdős',
    'intersection number blocking set small order projective plane',
]

S2 = [
    'covering number Galois planes small order',
    'covering number projective plane blocking',
    'blocking set at most points on every line projective plane',
    'sets of type (1,n) projective plane',
    'sets of class [1,n] projective plane',
    'Erdős Silverman Stein blocking set',
    'transversal projective plane bounded intersection',
    'blocking arcs projective plane',
    '(k,n)-arc blocking set',
    'Erdős problem 1159',
    'property B projective plane multiplicity',
    'polychromatic coloring projective plane lines',
    'hitting set lines evasive finite field',
    'blocking set bounded line intersection',
    'shallow blocking sets projective plane',
]

def slim_zb(d):
    # keep only fields needed later (the full answer carries long reference lists)
    out = []
    for r in (d.get("result") or []):
        out.append({k: r.get(k) for k in ("id", "identifier", "title", "year", "contributors",
                    "links", "msc", "keywords", "editorial_contributions", "source")})
    return {"total": (d.get("status") or {}).get("nr_total_results"), "result": out,
            "error": d.get("error")}

def run():
    zb, oa, s2 = {}, {}, {}
    for i, q in enumerate(ZB):
        u = ("https://api.zbmath.org/v1/document/_search?search_string="
             + urllib.parse.quote(q) + "&results_per_page=100")
        zb[q] = slim_zb(get(u)); time.sleep(1.5)
        print("zb", i, q, zb[q]["total"], flush=True)
    json.dump(zb, open(f"{OUT}/raw_zbmath.json", "w"))
    if len(sys.argv) > 2 and sys.argv[2] == "zb":
        return
    for q in OA:
        u = ("https://api.openalex.org/works?search=" + urllib.parse.quote(q)
             + "&per-page=50&select=id,doi,title,publication_year,authorships,"
               "primary_location,abstract_inverted_index,cited_by_count")
        oa[q] = get(u); time.sleep(1)
        print('oa', q, (oa[q].get('meta') or {}).get('count'), flush=True)
    json.dump(oa, open(f"{OUT}/raw_openalex.json", "w"))
    for q in S2:
        u = ("https://api.semanticscholar.org/graph/v1/paper/search?query="
             + urllib.parse.quote(q)
             + "&limit=50&fields=title,year,authors,abstract,externalIds,venue")
        s2[q] = get(u); time.sleep(3)
        print('s2', q, s2[q].get('total'), flush=True)
    json.dump(s2, open(f"{OUT}/raw_s2.json", "w"))

if __name__ == "__main__":
    run()
