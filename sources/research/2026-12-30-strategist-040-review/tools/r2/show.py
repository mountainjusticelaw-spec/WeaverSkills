import json, sys, pathlib
d = pathlib.Path('/home/claude/review-work/r2/src/code')
def show(sec, full=True, maxc=None):
    j = json.loads((d/f'code_{sec}.json').read_text(encoding='utf-8'))
    v = j['versions'][j.get('in_force_index') or 0]
    ts = v.get('text_source') or {}
    print(f"===== § {j['citation']} — {j['catchline']} | status={j['status']} | versions={j['version_count']} | {j['current_through']}")
    print(f"text_source: file={ts.get('source_file')} kind={ts.get('kind')} pages={ts.get('page_start')}-{ts.get('page_end')} supp_year={ts.get('supplement_year')}")
    print(f"source_link: {j.get('source_link')}")
    print(f"history: {v.get('history')}")
    n = v.get('notes') or {}
    for k in ('amendments','effective_date','editors_notes','code_commission_notes','delayed_effective_date'):
        if n.get(k): print(f"notes.{k}: {str(n[k])[:1500]}")
    if v.get('warnings'): print("warnings:", v['warnings'])
    t = v['text']
    if maxc: t = t[:maxc]
    if full: print("TEXT:\n" + t)
    print()
if __name__ == '__main__':
    for s in sys.argv[1:]:
        show(s)
