#!/usr/bin/env python3
"""Independent re-query of the wave-36 key papers (check.md).

Usage: python3 check_wave36.py OUTDIR
Fetches zbMATH Open records (by Zbl number), Crossref and OpenAlex records (by DOI)
and OpenAlex forward citations of Illes-Pisinger. Raw answers go to OUTDIR
(local scratch, not committed). Standard library only.
"""
import json, sys, time, urllib.parse, urllib.request, urllib.error, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "lit-check/0.1 (research script)"}
def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                try: return json.load(e)
                except Exception: return {"error": 404}
            time.sleep(4 * (k + 1)); err = str(e)
        except Exception as e:
            time.sleep(4 * (k + 1)); err = str(e)
    return {"error": err}
ZBL = {"IP01":"0967.90082","BI93":"0908.90185","ESS83":"0521.05004","AL85":"0597.05017",
       "Bo88":"0646.51015","Ta87":"0618.51004","BF99":"0935.51005","BF00":"0948.51009",
       "BD01":"1004.51013","Ba91":"0684.51007","BK91":"0742.51006","CdR08":"1203.51002",
       "DGMP08":"1178.51010","BCF24":"1533.51005","BCF25":"1570.51005","GS08":"1185.51011",
       "SzGW03":"1032.51011"}
DOI = {"IP01":"10.1023/A:1026517829321","Ta87":"10.1007/BF01225209","BF99":"10.1006/jcta.1998.2935",
       "BF00":"10.1023/A:1005169032357","BD01":"10.1137/S0895480100338002","Ba91":"10.1007/BF01198230",
       "CdR08":"10.55016/ojs/cdm.v3i1.61969","DGMP08":"10.2140/iig.2008.6.139","In26":"10.3390/math14071137",
       "BCF24":"10.1007/s00022-023-00702-5","BCF25":"10.1002/jcd.21995","GS08":"10.1007/s10623-007-9149-3",
       "SzGW03":"10.1007/s00022-003-1702-2","HN24":"10.1002/jcd.21968",
       "YY1":"10.5281/zenodo.24803087","YY2":"10.5281/zenodo.24803080","YY3":"10.5281/zenodo.24732985"}
res = {}
for k, z in ZBL.items():
    res["zb_"+k] = get("https://api.zbmath.org/v1/document/_search?" + urllib.parse.urlencode(
        {"search_string": "an:" + z, "results_per_page": 5})); time.sleep(1)
for k, d in DOI.items():
    res["cr_"+k] = get("https://api.crossref.org/works/" + urllib.parse.quote(d)); time.sleep(1)
    res["oa_"+k] = get("https://api.openalex.org/works/doi:" + d); time.sleep(1)
oa = res["oa_IP01"].get("id", "").rsplit("/", 1)[-1]
if oa:
    res["oa_IP01_citedby"] = get("https://api.openalex.org/works?filter=cites:" + oa + "&per-page=50")
# extra keyword probes for a published c(PG(2,q)) value or lower bound
for q in ['"covering number" "projective plane"', 'Illes Pisinger covering number Galois plane',
          'blocking set bounded number of points on each line projective plane Erdos']:
    res["oa_q_"+q] = get("https://api.openalex.org/works?per-page=50&search=" + urllib.parse.quote(q)); time.sleep(1)
for q in ['"covering number" & "projective plane"', '"covering number" & cc:51E21', 'Illés & cc:51E21']:
    res["zb_q_"+q] = get("https://api.zbmath.org/v1/document/_search?" + urllib.parse.urlencode(
        {"search_string": q, "results_per_page": 100})); time.sleep(1)
json.dump(res, open(os.path.join(OUT, "raw_check.json"), "w"))
