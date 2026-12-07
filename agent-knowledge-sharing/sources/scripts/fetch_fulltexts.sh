#!/bin/bash
# 인용 논문 전체의 PDF를 로컬 폴더(sources/fulltext-local/)에 받는다.
# 개인 열람용이며 git에는 올리지 않는다(.gitignore). arXiv 기본 라이선스 논문은 재배포할 수 없다.
# 사용: bash sources/scripts/fetch_fulltexts.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$HERE/fulltext-local"
mkdir -p "$OUT"
grep -oE '"id": "[0-9]{4}\.[0-9]{4,5}"' "$HERE/arxiv-papers.json" | grep -oE '[0-9]{4}\.[0-9]{4,5}' | while read -r id; do
  [ -s "$OUT/$id.pdf" ] && continue
  curl -sL --max-time 180 -o "$OUT/$id.pdf" "https://arxiv.org/pdf/$id" && echo "$id"
  sleep 3   # arXiv의 요청 간격 권고를 따른다
done
