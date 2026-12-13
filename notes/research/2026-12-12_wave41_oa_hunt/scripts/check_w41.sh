#!/bin/bash
# Re-queries the metadata behind the wave-41 memo (used for check.md). Output goes to ./cache (not committed).
cd "$(dirname "$0")"; mkdir -p cache
for d in 10.1023/A:1026517829321 10.1007/s00022-003-1702-2 10.1007/s10623-007-9149-3 \
         10.1016/j.disc.2004.12.015 10.1090/S0894-0347-1994-1224593-5; do
  f=$(echo "$d" | tr '/:' '__')
  curl -s "https://api.crossref.org/works/$d" -o "cache/cr_$f.json"
  curl -s "https://api.openalex.org/works/doi:$d?select=id,title,publication_year,open_access,locations" -o "cache/oa_$f.json"
  sleep 1
done
for id in 2242135 493403; do curl -s "https://api.zbmath.org/v1/document/$id" -o "cache/zb_$id.json"; sleep 1; done
curl -s "https://api.zbmath.org/v1/document/_search?search_string=Galois-planes%20covering%20number&results_per_page=20" -o cache/zb_ip01.json
curl -s "https://api.openalex.org/works?filter=cites:W2130964243&select=id,title,publication_year,doi" -o cache/oa_cites_ip01.json
# OpenAlex full-text index: which works contain the phrase "covering number" together with "projective plane"
curl -s "https://api.openalex.org/works?search=%22covering%20number%22%20%22projective%20plane%22&select=id,title,publication_year,doi&per_page=50" -o cache/oa_ft_covering.json
curl -s "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1023/A:1026517829321?fields=title,year,authors,citationCount,isOpenAccess,openAccessPdf,externalIds" -o cache/s2_ip01.json
echo DONE
