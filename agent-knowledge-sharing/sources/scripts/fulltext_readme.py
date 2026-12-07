# usage: python3 -I fulltext_readme.py <arxiv-papers.json> <sources_result.tsv> <out README.md>
import sys, json, os
src, res, out = sys.argv[1], sys.argv[2], sys.argv[3]
info = {}
for l in open(res, encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    info[c[0]] = c
rows = [r for r in json.load(open(src, encoding='utf-8')) if r.get('fulltext_in_repo')]
nc = [r for r in rows if 'NC' in r['license']]
ntex = sum(1 for r in rows if r['fulltext_path'].endswith('/'))
with open(out, 'w', encoding='utf-8') as f:
    f.write('# 논문 본문 저장본\n\n')
    f.write(f'Creative Commons 라이선스로 공개된 인용 논문 {len(rows)}편의 본문이다. 2026-12-07에 arXiv에서 받았다.\n\n')
    f.write(f'- **TeX 원본 ({ntex}편)**: `<arXiv ID>/` 폴더. arXiv에 올라간 저자의 소스 묶음에서 본문 텍스트 파일(`.tex`, `.bib`, `.bbl`)만 그대로 꺼냈다. 그림과 스타일 파일은 크기 때문에 넣지 않았고, 파일 내용은 고치지 않았다. 그림까지 보려면 표의 HTML이나 PDF 링크를 연다.\n')
    f.write('- **텍스트**: TeX 원본이 없는 논문은 arXiv PDF를 pdftotext로 바꾼 `<arXiv ID>.txt`를 넣었다. 2단 편집의 줄 섞임, 수식·표 깨짐이 있을 수 있다.\n')
    f.write('- **PDF 원본**: 변경 금지(ND) 조건이 붙은 논문은 일부만 꺼내는 것도 변경으로 볼 여지가 있어, 원본 PDF를 그대로 넣었다.\n')
    f.write('- 저작권은 각 저자에게 있고, 아래 표의 라이선스 조건으로 재배포한다. 라이선스 원문은 표의 링크에 있다. TeX 원본에서 그림을 뺀 것은 라이선스가 요구하는 변경 표시에 해당하므로 여기에 밝힌다.\n')
    if nc:
        f.write(f'- NC(비상업) 조건이 붙은 {len(nc)}편은 비상업적 목적으로만 재배포할 수 있다. 이 리포를 상업적 목적으로 배포한다면 해당 파일을 빼야 한다.\n')
    f.write('- 나머지 인용 논문은 arXiv 기본 라이선스라 재배포할 수 없어 넣지 않았다. `../scripts/fetch_fulltexts.sh`로 개인 열람용 PDF를 받을 수 있다.\n\n')
    f.write('| arXiv | 제목 | 저자 | 라이선스 | 저장본 | 보기 |\n|---|---|---|---|---|---|\n')
    for r in rows:
        au = ', '.join(r['authors'][:3]) + (' 외' if len(r['authors']) > 3 else '')
        t = r['title'].replace('|', '\\|')
        lic = f"[{r['license']}]({r['license_url']})" if r['license_url'].startswith('http') else r['license']
        p = r['fulltext_path']
        if p.endswith('/'):
            c = info.get(r['id'], [])
            n = c[2] if len(c) > 2 else '?'
            kb = round(int(c[3]) / 1024) if len(c) > 3 and c[3].isdigit() else '?'
            store = f"[TeX 원본]({p.replace('fulltext/', '')}) ({n}개 파일, {kb} KB)"
        elif p.endswith('.txt'):
            store = f"[텍스트]({os.path.basename(p)}) (PDF 변환)"
        else:
            store = f"[PDF 원본]({os.path.basename(p)})"
        view = ' · '.join(x for x in [f"[HTML]({r['html_url']})" if r.get('html_url') else '', f"[PDF]({r['pdf_url']})"] if x)
        f.write(f"| [{r['id']}]({r['abs_url']}) | {t} | {au} | {lic} | {store} | {view} |\n")
print(len(rows), 'rows;', ntex, 'tex;', len(nc), 'nc')
