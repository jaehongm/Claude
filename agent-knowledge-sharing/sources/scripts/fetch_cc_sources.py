# usage: python3 -I fetch_cc_sources.py <scratch_dir> <dest_dir>
# For each Creative Commons-licensed paper in licenses.tsv, download the arXiv e-print (source)
# and keep only text source files (.tex, .bib, .bbl). Figures and style files are not kept.
import sys, os, io, re, gzip, tarfile, subprocess, time
S, DEST = sys.argv[1], sys.argv[2]
RAW = os.path.join(S, 'arxiv_raw', 'eprint'); os.makedirs(RAW, exist_ok=True); os.makedirs(DEST, exist_ok=True)
KEEP = ('.tex', '.bib', '.bbl')
MAXF = 3 * 1024 * 1024
ids = [l.split('\t')[0] for l in open(os.path.join(S, 'licenses.tsv'), encoding='utf-8') if 'creativecommons.org' in l]
log = open(os.path.join(S, 'sources_result.tsv'), 'w', encoding='utf-8')
def curl(args):
    return subprocess.run(['curl', '-sL', '--max-time', '180'] + args, capture_output=True, text=True).stdout.strip()
for aid in ids:
    raw = os.path.join(RAW, aid)
    curl(['-o', raw, f'https://arxiv.org/e-print/{aid}'])
    html = curl(['-o', '/dev/null', '-w', '%{http_code}', f'https://arxiv.org/html/{aid}'])
    data = open(raw, 'rb').read() if os.path.exists(raw) else b''
    kind, n, size, skipped = 'none', 0, 0, 0
    if data[:2] == b'\x1f\x8b':
        try: data = gzip.decompress(data)
        except Exception: data = b''
    if data[:4] == b'%PDF':
        kind = 'pdf-only'
    elif len(data) > 262 and data[257:262] == b'ustar':
        out = os.path.join(DEST, aid); os.makedirs(out, exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            sel = []
            for m in tf.getmembers():
                if m.isfile() and m.name.lower().endswith(KEEP):
                    if m.size > MAXF: skipped += 1; continue
                    sel.append(m)
            tf.extractall(path=out, members=sel, filter='data')
            n = len(sel); size = sum(m.size for m in sel)
        kind = 'tex' if n else 'tar-no-text'
        if not n: os.rmdir(out)
    elif data and (b'\\documentclass' in data[:200000] or b'\\begin{document}' in data):
        out = os.path.join(DEST, aid); os.makedirs(out, exist_ok=True)
        open(os.path.join(out, 'main.tex'), 'wb').write(data); kind, n, size = 'tex', 1, len(data)
    log.write(f'{aid}\t{kind}\t{n}\t{size}\t{skipped}\t{html}\n'); log.flush()
    print(aid, kind, n, size, html, flush=True)
    time.sleep(3)
print('done')
