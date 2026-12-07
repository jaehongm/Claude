# 수집 자료

**수집일:** 2026년 12월 7일
**용도:** 01~04 문서의 근거 자료와 검증 기록을 보관한다. 문서를 읽다가 근거를 직접 확인하거나, 다음 리뷰에서 다시 쓰기 위한 것이다.

## 구성

| 파일·폴더 | 내용 | 출처와 이용 조건 |
|---|---|---|
| [arxiv-papers.md](arxiv-papers.md) | 인용·검토한 arXiv 논문 104편의 서지 정보, 라이선스, 초록 (공개일 순) | arXiv API. 서술 메타데이터(제목·저자·초록)는 arXiv가 CC0로 공개 |
| [arxiv-papers.json](arxiv-papers.json) | 같은 내용의 기계 판독용 파일 | 같음 |
| [fulltext/](fulltext/README.md) | 재배포가 허용된 55편의 본문: TeX 원본 53편(텍스트 파일만), PDF 텍스트 변환 1편, PDF 원본 1편 | 논문별 Creative Commons 라이선스 |
| [verification-excerpts.md](verification-excerpts.md) | 초록에 없는 수치·주장 31건을 본문에서 확인한 발췌 | 검증 목적의 짧은 인용 |
| [search-log.md](search-log.md) | 이 연구에서 실행한 웹 검색 86건과 웹 페이지 열람 5건의 결과 원문 | 당시 검색·열람 도구가 만든 요약 |
| [scripts/](scripts/README.md) | 수집에 쓴 스크립트, 전체 PDF를 로컬에 받는 스크립트 | — |

## 본문을 104편 모두 넣지 않은 이유

- arXiv 이용 약관은 서술 메타데이터(제목·저자·초록 등)를 CC0로 자유롭게 쓰게 한다. 반면 논문 본문(PDF 등)은 저작권자의 허락이 있거나 논문의 라이선스가 허용할 때만 저장·재배포하게 한다([arXiv API 이용 약관](https://info.arxiv.org/help/api/tou.html)).
- 104편의 라이선스를 arXiv에서 하나씩 확인했다.
  - CC BY 4.0: 52편
  - CC BY-NC-SA 4.0: 2편
  - CC BY-NC-ND 4.0: 1편
  - arXiv 기본 라이선스: 49편. arXiv에만 배포를 허락한 라이선스라 제3자가 재배포할 수 없다.
- 그래서 CC 라이선스 55편만 본문을 넣었다. 나머지 49편은 [arxiv-papers.md](arxiv-papers.md)에 초록과 링크로 남겼다.
- 49편도 모두 arXiv에서 공개적으로 받을 수 있다. `bash sources/scripts/fetch_fulltexts.sh`를 실행하면 104편 전체 PDF를 `sources/fulltext-local/`에 받는다. 이 폴더는 git에 올라가지 않는다(`.gitignore`).
- NC(비상업) 조건이 붙은 3편은 비상업적 목적으로만 재배포할 수 있다. 이 리포를 상업적 목적으로 배포한다면 해당 파일을 빼야 한다([fulltext/README.md](fulltext/README.md)에 표시).

## 수집 방법

- 서지와 초록: arXiv API(export.arxiv.org)
- 라이선스: arXiv OAI-PMH(oaipmh.arxiv.org)의 논문별 `license` 필드
- 본문: arXiv의 소스 묶음(e-print)에서 `.tex`·`.bib`·`.bbl` 파일만 그대로 꺼냈다. 그림과 스타일 파일은 넣지 않았다. 55편을 PDF로 넣으면 약 134MB라서 텍스트 원본으로 바꿨고, 본문 폴더는 약 11MB가 됐다.
  - 소스가 없는 BECOS(2611.40983)는 PDF를 pdftotext로 텍스트로 바꿨다.
  - 변경 금지(ND) 조건이 붙은 2603.20357은 일부만 꺼내는 것도 변경으로 볼 여지가 있어 원본 PDF(약 240KB)를 넣었다.
- 본문 대조(verification-excerpts.md)는 PDF를 텍스트로 바꾼 작업 사본에서 했다.
- arXiv 요청 사이에는 3초 안팎의 간격을 두었다.
- 검색 기록의 결과는 당시 검색 도구가 만든 요약이라 원문과 다를 수 있다. 원문 대조로 바뀐 내용은 [04 문서](../04-review-recent-3months.md) 1.3에 있다.

## 수집하지 못한 것

- aaif.io, openai.com, docs.github.com의 페이지: 조사 환경에서 열리지 않아 검색 요약만 있다(search-log.md).
- arXiv 밖 논문(COLLABMEM, NeurIPS 페이지의 논문, REALM 2026): 서지와 검색 요약만 있다.
- Claude Code 문서(code.claude.com)와 Claude changelog: 열람 도구의 요약은 search-log.md에 있고, 페이지 원문은 저장하지 않았다.
