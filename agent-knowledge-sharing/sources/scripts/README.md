# 수집 스크립트

2026-12-07 수집 때 쓴 스크립트다. `fetch_fulltexts.sh`만 이 리포에서 바로 실행할 수 있고, 나머지는 작업 폴더 구조를 전제로 하는 기록용이다.

| 스크립트 | 하는 일 | 인자 |
|---|---|---|
| `fetch_fulltexts.sh` | 인용 논문 전체 PDF를 `sources/fulltext-local/`에 받는다 (git 제외, 개인 열람용) | 없음 |
| `fetch_license.sh` | arXiv OAI-PMH(oaipmh.arxiv.org)에서 논문별 라이선스를 받아 `licenses.tsv`로 저장 | 작업 폴더 (`all_ids.txt` 필요) |
| `fetch_cc_sources.py` | CC 라이선스 논문의 소스 묶음(e-print)을 받아 `.tex`·`.bib`·`.bbl`만 꺼낸다. 압축 해제는 Python tarfile의 `data` 필터로 경로 이탈을 막는다 | 작업 폴더, 저장 폴더 |
| `catalog.py` | arXiv API 응답(XML)과 라이선스로 `arxiv-papers.md`·`.json` 생성 | 작업 폴더, 문서 폴더, 출력 폴더 |
| `fulltext_readme.py` | `fulltext/README.md`의 라이선스·저작자 표 생성 | 목록 JSON, 소스 수집 결과, 출력 파일 |
| `excerpts.py` | 본문 텍스트에서 확인 문구를 찾아 발췌 표 생성 | 본문 텍스트 폴더 |

arXiv 이용 약관에 따라 요청 사이에 3초 안팎의 간격을 두었다.
