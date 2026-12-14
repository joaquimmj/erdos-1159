#!/usr/bin/env python3
"""Look up bibliographic metadata and open-access locations for a list of works.

Usage: python3 oa_lookup.py OUT.json
Queries Crossref (title search -> DOI), Unpaywall (DOI -> OA locations) and
OpenAlex (DOI -> OA url, cited_by_count). Writes metadata only (no full text).
"""
import json, sys, time, urllib.parse, urllib.request

EMAIL = "research@example.org"
WORKS = [
    # key, query string (title + author), optional known DOI
    ("LS81", "Remarks on a theorem of Redei Lovasz Schrijver", None),
    ("BBBSS99", "On the number of slopes of the graph of a function defined on a finite field", "10.1006/jcta.1998.2915"),
    ("Ball03", "The number of directions determined by a function over a finite field", "10.1016/j.jcta.2003.09.006"),
    ("Gacs03", "On a generalization of Redei's theorem Gacs", "10.1007/s00493-003-0035-1"),
    ("Szonyi96", "On the number of directions determined by a set of points in an affine Galois plane", "10.1006/jcta.1996.0043"),
    ("Szonyi97", "Blocking sets in Desarguesian affine and projective planes", "10.1006/ffta.1996.0176"),
    ("Ball96", "Multiple blocking sets and arcs in finite planes", "10.1112/jlms/54.3.581"),
    ("BallBlokhuis96", "On the size of a double blocking set in PG(2,q)", "10.1006/ffta.1996.0009"),
    ("Blokhuis94", "On the size of a blocking set in PG(2,p)", "10.1007/BF01305953"),
    ("BSS99", "Lacunary polynomials, multiple blocking sets and Baer subplanes", "10.1112/S0024610799007875"),
    ("BSW03", "On sets without tangents in Galois planes of even order", "10.1023/A:1024102215347"),
    ("FST13", "The number of directions determined by less than q points", "10.1007/s10801-012-0359-5"),
    ("DSW21", "On the directions determined by a Cartesian product in an affine Galois plane", None),
    ("BallSerra09", "Punctured combinatorial Nullstellensatz", "10.1007/s00493-009-2509-z"),
    ("DKSS13", "Extensions to the method of multiplicities with applications to Kakeya sets and mergers", "10.1137/100783704"),
    ("HegerNagy25", "Avoiding secants of given size in finite projective planes", None),
    ("AlonFuredi93", "Covering the cube by affine hyperplanes", "10.1006/eujc.1993.1011"),
    ("SzonyiWeiner11", "Small blocking sets in higher dimensions", "10.1016/j.jcta.2010.06.001"),
    ("SzonyiWeiner14", "On the stability of the sizes of blocking sets  t-fold Szonyi Weiner", None),
    ("Weiner_mod", "Szonyi Weiner a stability theorem for lines in Galois planes", None),
    ("Sziklai08", "On small blocking sets and their linearity", "10.1016/j.jcta.2007.12.006"),
    ("KissSomlai", "Special directions on the finite affine plane Kiss Somlai", None),
    ("ASW", "Adriaensen Szonyi Weiner directions multisets modular", None),
    ("BlokhuisBrouwerSzonyi", "Blokhuis Brouwer Szonyi covering all points except one", None),
    ("Ball_t_fold_survey", "Blocking sets, minimal codewords Ball", None),
    ("Szonyi_fewvalues", "Szonyi polynomials with few distinct values", None),
    ("BlokhuisSzonyiWeiner_semiovals", "Blokhuis Szonyi Weiner sets of even type", None),
]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "lit-lookup/0.1 (mailto:%s)" % EMAIL})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())

def crossref(q):
    u = "https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(q)
    try:
        items = get(u)["message"]["items"]
    except Exception as e:
        return [{"error": str(e)}]
    return [{"doi": it.get("DOI"), "title": (it.get("title") or [""])[0],
             "container": (it.get("container-title") or [""])[0],
             "year": (it.get("issued", {}).get("date-parts") or [[None]])[0][0],
             "authors": [a.get("family") for a in it.get("author", [])]} for it in items]

def unpaywall(doi):
    try:
        d = get("https://api.unpaywall.org/v2/%s?email=%s" % (doi, EMAIL))
    except Exception as e:
        return {"error": str(e)}
    return {"is_oa": d.get("is_oa"), "locations": [
        {"url": l.get("url_for_pdf") or l.get("url"), "host_type": l.get("host_type"), "version": l.get("version")}
        for l in d.get("oa_locations", [])]}

def openalex(doi):
    try:
        d = get("https://api.openalex.org/works/doi:" + doi)
    except Exception as e:
        return {"error": str(e)}
    return {"id": d.get("id"), "cited_by_count": d.get("cited_by_count"),
            "oa_url": (d.get("open_access") or {}).get("oa_url")}

out = {}
for key, q, doi in WORKS:
    rec = {"query": q, "given_doi": doi, "crossref": crossref(q)}
    d = doi or (rec["crossref"][0].get("doi") if rec["crossref"] else None)
    if d:
        rec["unpaywall"] = unpaywall(d)
        rec["openalex"] = openalex(d)
    out[key] = rec
    time.sleep(0.5)
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
