import re,html,pathlib,sys
t=pathlib.Path('/home/claude/review-work/r2/src/rules/gabar_handbook.html').read_text(encoding='utf-8',errors='replace')
def dec(s):
    s = s.replace('\\r','').replace('\\n','\n').replace('\\t',' ').replace('\\"','"').replace('\\/','/')
    for _ in range(3): s = html.unescape(s)
    s = re.sub(r'<br\s*/?>','\n', s, flags=re.I)
    s = re.sub(r'</p>|</h\d>|</div>|</ol>|</ul>','\n', s, flags=re.I)
    s = re.sub(r'<ol[^>]*>','\n[OL]', s, flags=re.I)
    s = re.sub(r'<li[^>]*>','\n  [LI] ', s, flags=re.I)
    s = re.sub(r'</li>','', s, flags=re.I)
    s = re.sub(r'<[^>]+>','', s)
    s = s.replace('\xa0',' ')
    s = re.sub(r'[ \t]+',' ', s)
    return re.sub(r'\n\s*\n+','\n', s)
def around(pat, before, after, occ=0):
    ms=[m.start() for m in re.finditer(pat, t)]
    i=ms[occ]
    return dec(t[max(0,i-before):i+after])
if __name__=='__main__':
    pat=sys.argv[1]; b=int(sys.argv[2]); a=int(sys.argv[3]); occ=int(sys.argv[4]) if len(sys.argv)>4 else 0
    print(around(pat,b,a,occ))
