#!/bin/bash
# usage: bash compute/xcc/collect.sh <run_id> <outdir>
# One file per job of an Actions run of compute.yml: the job log with GitHub's timestamp prefixes stripped, keeping only the
# TOOLS / XITEM / XGUARD / MODEL / RSOL lines that compute/xcc/accept.py reads (accept.py checks the TOOLS lines per file).
run=$1; out=$2; mkdir -p "$out"
for j in $(gh api --paginate "repos/joaquimmj/erdos-1159/actions/runs/$run/jobs?per_page=100" --jq '.jobs[] | select(.name | startswith("run")) | select(.status == "completed") | .id'); do
  [ -s "$out/job_$j.txt" ] && continue
  gh api "repos/joaquimmj/erdos-1159/actions/jobs/$j/logs" | tr -d '\r' | sed -E 's/^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z //' \
    | grep -E '^(TOOLS|XITEM|XGUARD|MODEL|RSOL)' > "$out/job_$j.tmp" && mv "$out/job_$j.tmp" "$out/job_$j.txt"
done
ls "$out" | wc -l
