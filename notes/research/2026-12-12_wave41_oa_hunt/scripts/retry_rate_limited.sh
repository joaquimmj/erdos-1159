#!/bin/bash
# Retries the rate-limited full-text search endpoints (Semantic Scholar snippet search, scholar.archive.org).
# Writes results to ./cache (not committed). On 2026-12-13 every call returned 429 / "Rate limit reached".
cd "$(dirname "$0")"
qs=("Illés Pisinger covering number Galois planes" "covering number finite projective planes blocking set Erdős" "Erdős problem blocking set bounded number of points on each line projective plane")
i=0
for q in "${qs[@]}"; do
  for t in 1 2 3 4 5 6; do
    code=$(curl -s -m 40 -G "https://api.semanticscholar.org/graph/v1/snippet/search" --data-urlencode "query=$q" --data-urlencode "limit=15" -o cache/snip_$i.json -w "%{http_code}")
    echo "s2 $i $code"; [ "$code" = 200 ] && break; sleep 45
  done
  i=$((i+1)); sleep 10
done
for q in 'Illes Pisinger "covering number"' '"Random constructions and density results"' '"spectrum of minimal blocking sets"'; do
  for t in 1 2 3 4; do
    curl -s -m 40 -G "https://scholar.archive.org/search" --data-urlencode "q=$q" -o cache/sa_$i.html
    if grep -q "Rate limit" cache/sa_$i.html; then echo "sa $i rl"; sleep 90; else echo "sa $i ok"; break; fi
  done
  i=$((i+1))
done
echo DONE
