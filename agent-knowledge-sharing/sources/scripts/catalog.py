import sys, re, os, json, glob, xml.etree.ElementTree as ET
S, DOCS, OUTDIR = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
entries = {}
for p in sorted(glob.glob(os.path.join(S, 'arxiv_raw', 'batch*.xml'))):
    root = ET.parse(p).getroot()
    for e in root.findall('a:entry', ns):
        url = (e.findtext('a:id', '', ns) or '').strip()
        m = re.search(r'abs/(\d{4}\.\d{4,5})(v\d+)?', url)
        if not m: continue
        aid = m.group(1); ver = m.group(2) or ''
        pc = e.find('arxiv:primary_category', ns)
        entries[aid] = {
            'id': aid, 'latest_version': ver,
            'title': re.sub(r'\s+', ' ', e.findtext('a:title', '', ns) or '').strip(),
            'authors': [a.findtext('a:name', '', ns) for a in e.findall('a:author', ns)],
            'published': (e.findtext('a:published', '', ns) or '')[:10],
            'updated': (e.findtext('a:updated', '', ns) or '')[:10],
            'primary_category': pc.get('term') if pc is not None else '',
            'comment': re.sub(r'\s+', ' ', e.findtext('arxiv:comment', '', ns) or '').strip(),
            'abstract': re.sub(r'\s+', ' ', e.findtext('a:summary', '', ns) or '').strip(),
            'abs_url': f'https://arxiv.org/abs/{aid}', 'pdf_url': f'https://arxiv.org/pdf/{aid}',
        }
lic = {}
lp = os.path.join(S, 'licenses.tsv')
if os.path.exists(lp):
    for l in open(lp, encoding='utf-8'):
        a, b = l.rstrip('\n').split('\t', 1); lic[a] = b
cites = {}
for d in sorted(glob.glob(os.path.join(DOCS, '0*.md'))):
    name = os.path.basename(d)[:2]
    t = open(d, encoding='utf-8').read()
    for aid in set(re.findall(r'arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})', t)):
        cites.setdefault(aid, []).append(name)
ft = {}
ftdir = os.path.join(OUTDIR, 'fulltext')
if os.path.isdir(ftdir):
    for f in os.listdir(ftdir):
        full = os.path.join(ftdir, f)
        if os.path.isdir(full) and re.fullmatch(r'\d{4}\.\d{4,5}', f): ft[f] = f'fulltext/{f}/'
        elif re.fullmatch(r'\d{4}\.\d{4,5}\.(txt|pdf)', f): ft[f[:-4]] = f'fulltext/{f}'
html_ok = set()
rp = os.path.join(S, 'sources_result.tsv')
if os.path.exists(rp):
    for l in open(rp, encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if len(c) >= 6 and c[5] == '200': html_ok.add(c[0])
def lic_label(u):
    if not u: return '확인 안 됨'
    if 'nonexclusive-distrib' in u or u.startswith('(none'): return 'arXiv 기본 라이선스 (재배포 불가)'
    m = re.search(r'creativecommons\.org/(licenses|publicdomain)/([a-z-]+)/([\d.]+)', u)
    if m: return ('CC0 ' if m.group(2) == 'zero' else 'CC ' + m.group(2).upper() + ' ') + m.group(3)
    return u
rows = []
for aid, e in entries.items():
    e['license_url'] = lic.get(aid, '')
    e['license'] = lic_label(lic.get(aid, ''))
    e['cited_in'] = sorted(cites.get(aid, []))
    e['fulltext_in_repo'] = aid in ft
    e['fulltext_path'] = ft.get(aid, '')
    e['html_url'] = f'https://arxiv.org/html/{aid}' if aid in html_ok else ''
    rows.append(e)
rows.sort(key=lambda r: (r['published'], r['id']))
json.dump(rows, open(os.path.join(OUTDIR, 'arxiv-papers.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(OUTDIR, 'arxiv-papers.md'), 'w', encoding='utf-8') as f:
    f.write('# 인용 논문 목록과 초록 (arXiv)\n\n')
    f.write('이 연구(01~04 문서)가 인용하거나 검토한 arXiv 논문의 서지 정보와 초록이다. 최초 버전 공개일 순서로 정렬했다.\n\n')
    f.write('- 서지 정보와 초록은 arXiv API로 2026-12-07에 받았다. arXiv는 제목·저자·초록 같은 서술 메타데이터를 [CC0](https://info.arxiv.org/help/api/tou.html)로 공개한다.\n')
    f.write('- 라이선스는 arXiv OAI-PMH의 논문별 `license` 필드다. 본문은 재배포가 허용된(Creative Commons) 논문만 `fulltext/`에 넣었다.\n')
    f.write('- "인용 문서"는 이 폴더 상위의 01~04 문서 중 이 논문에 링크한 문서다.\n\n')
    f.write(f'총 {len(rows)}편, 그중 본문 포함 {sum(r["fulltext_in_repo"] for r in rows)}편.\n\n')
    f.write('| 공개일 | arXiv | 제목 | 라이선스 | 본문 | 인용 문서 |\n|---|---|---|---|---|---|\n')
    for r in rows:
        title = r['title'].replace('|', '\\|')
        f.write(f"| {r['published']} | [{r['id']}](#{r['id'].replace('.', '')}) | {title} | {r['license']} | {'포함' if r['fulltext_in_repo'] else '링크'} | {', '.join(r['cited_in']) or '-'} |\n")
    f.write('\n---\n')
    for r in rows:
        f.write(f"\n<a id=\"{r['id'].replace('.', '')}\"></a>\n### {r['id']}: {r['title']}\n\n")
        f.write(f"- 저자: {', '.join(r['authors'])}\n")
        f.write(f"- 최초 공개: {r['published']} · 최신 버전: {r['latest_version'] or '-'} ({r['updated']}) · 분류: {r['primary_category']}\n")
        if r['comment']: f.write(f"- 비고(저자 기재): {r['comment']}\n")
        f.write(f"- 라이선스: {r['license']}" + (f" ({r['license_url']})" if r['license_url'] and r['license_url'].startswith('http') else '') + '\n')
        f.write(f"- 링크: [초록]({r['abs_url']}) · [PDF]({r['pdf_url']})" + (f" · [HTML]({r['html_url']})" if r['html_url'] else '') + (f" · [저장본]({r['fulltext_path']})" if r['fulltext_in_repo'] else '') + '\n')
        f.write(f"- 인용 문서: {', '.join(r['cited_in']) or '-'}\n\n")
        f.write(f"> {r['abstract']}\n")
print(len(rows), 'entries;', sum(1 for r in rows if r['license_url']), 'with license')
