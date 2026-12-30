import json, pathlib, re, html, sys, unicodedata
d = pathlib.Path('/home/claude/review-work/r2/src/cases')
def norm(s):
    s = unicodedata.normalize('NFKC', html.unescape(s))
    s = s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\u00ad','')
    return re.sub(r'\s+',' ', s)
def load(name):
    j = json.loads((d/f'cap_{name}.json').read_text())
    h = (d/f'cap_{name}.html').read_text()
    return j, h
def meta(name):
    j, h = load(name)
    cb = j['casebody']
    print(f"== {name}: {j['name_abbreviation']} | {[c['cite'] for c in j['citations']]} | {j['decision_date']} | pages {j['first_page']}-{j['last_page']}")
    print("   judges line:", cb.get('judges'))
    for o in cb['opinions']:
        print(f"   opinion: {o['type']:12s} author={o.get('author')!r:45} chars={len(o['text'])}")
def page_of(name, phrase):
    """page label in force where phrase starts, from the HTML page-label anchors"""
    j, h = load(name)
    # replace page-label anchors with a marker
    h2 = re.sub(r'<a[^>]*class="page-label"[^>]*>\*?(\d+)</a>', r' [[PAGE \1]] ', h)
    h2 = re.sub(r'<a[^>]*class="footnotemark"[^>]*>.*?</a>', '', h2, flags=re.S)
    txt = norm(re.sub(r'<[^>]+>', '', h2))
    p = norm(phrase)
    i = txt.find(p)
    if i < 0:
        # try loose: first 40 chars
        i = txt.find(p[:40])
        if i < 0: return None, None
    pages = re.findall(r'\[\[PAGE (\d+)\]\]', txt[:i])
    start = pages[-1] if pages else str(j['first_page'])
    # which opinion section? find headings of opinions in the html by order
    return start, txt[max(0,i-60):i+len(p)+40]
if __name__ == '__main__':
    for n in sys.argv[1:]: meta(n)
