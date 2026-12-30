import json, pathlib, re, subprocess, sys, unicodedata
d = pathlib.Path('/home/claude/review-work/r2/src/code')
pdf = sys.argv[1]; secs = sys.argv[2:]
def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('\u00ad','')
    s = re.sub(r'-\s*\n\s*', '', s)          # join hyphenated line breaks
    s = s.replace('‘‘','"').replace('’’','"').replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")
    s = re.sub(r'\s+', ' ', s)
    return s.strip()
def nohy(s): return s.replace('-', '').replace(' ', '')
for sec in secs:
    j = json.loads((d/f'code_{sec}.json').read_text())
    v = j['versions'][j.get('in_force_index') or 0]; ts = v['text_source']
    a, b = ts['page_start'], ts['page_end']
    out = subprocess.run(['pdftotext','-f',str(a),'-l',str(b),'-layout',pdf,'-'], capture_output=True, text=True).stdout
    # drop running heads / page numbers lines
    lines = [l for l in out.splitlines() if not re.match(r'^\s*\d+\s*$', l) and not re.match(r'^\s*\d[\d\w.-]*\s+[A-Z /,.-]+\s+\d[\d\w.-]*\s*$', l)]
    page = nohy(norm('\n'.join(lines)))
    sents = [s for s in re.split(r'(?<=[.;:])\s+', norm(v['text'])) if len(s) > 25]
    miss = [s for s in sents if nohy(s) not in page]
    print(f"§ {sec}: PDF pp.{a}-{b}: {len(sents)-len(miss)}/{len(sents)} mirror sentences found verbatim in the official PDF text" + ("" if not miss else " | NOT FOUND: " + " || ".join(m[:140] for m in miss[:6])))
