#!/bin/bash
# usage: fetch_license.sh <scratch_dir>
S="$1"
mkdir -p "$S/arxiv_raw/oai"
: > "$S/licenses.tsv"
while read -r id; do
  out="$S/arxiv_raw/oai/$id.xml"
  for t in 1 2 3; do
    curl -sL --max-time 60 -o "$out" "https://oaipmh.arxiv.org/oai?verb=GetRecord&identifier=oai:arXiv.org:$id&metadataPrefix=arXiv"
    if grep -q "<arXiv" "$out"; then break; fi
    sleep 10
  done
  lic=$(grep -oE '<license>[^<]*</license>' "$out" | sed -E 's#</?license>##g' | head -1)
  [ -z "$lic" ] && { grep -q "<arXiv" "$out" && lic="(none: default arXiv license)" || lic="(fetch failed)"; }
  printf '%s\t%s\n' "$id" "$lic" >> "$S/licenses.tsv"
  sleep 2
done < "$S/all_ids.txt"
echo "done: $(wc -l < "$S/licenses.tsv") licenses"
