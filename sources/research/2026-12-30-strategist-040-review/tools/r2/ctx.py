import json, re, sys
sys.path.insert(0, '/home/claude/review-work/r2/tools')
from cap import norm, load
def text_with_pages(name):
    j, h = load(name)
    h2 = re.sub(r'<a[^>]*class="page-label"[^>]*>\*?(\d+)</a>', r' [[PAGE \1]] ', h)
    h2 = re.sub(r'<a[^>]*class="footnotemark"[^>]*>(.*?)</a>', r' [fn\1] ', h2, flags=re.S)
    return norm(re.sub(r'<[^>]+>', ' ', h2))
def show(name, phrase, before=350, after=450, all_=False):
    t = text_with_pages(name)
    p = norm(phrase)
    i = 0; n = 0
    while True:
        i = t.find(p, i)
        if i < 0: break
        n += 1
        print(f"--- {name} :: '{phrase}' (hit {n})")
        print(t[max(0, i-before): i+len(p)+after])
        i += len(p)
        if not all_: break
    if n == 0: print(f"--- {name} :: '{phrase}' NOT FOUND")
def ops(name):
    j, h = load(name)
    for o in j['casebody']['opinions']:
        tx = norm(o['text'])
        print(f"--- {name} opinion {o['type']} / {o.get('author')} / {len(tx)} chars")
        print("   START:", tx[:260])
        print("   END  :", tx[-260:])
if __name__ == '__main__':
    show('C80_bac', "no evidence sufficient to create a jury issue on at least one essential element", 500, 900)
    show('C94_aldworth', "5-6-36", 500, 500, all_=True)
    ops('C79_dodd'); ops('C81_miller'); ops('C86_phillips'); ops('C85_mcdonough'); ops('C78_pfeiffer')
    show('C86_phillips', "that the trial court was without power or authority to amend the pretrial order", 300, 200)
    show('C85_mcdonough', "The fact that a defense, even an affirmative defense", 400, 300)
