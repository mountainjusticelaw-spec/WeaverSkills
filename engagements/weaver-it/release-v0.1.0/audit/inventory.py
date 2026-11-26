"""Read-only metadata, hash and lexical review. Does not extract or execute input."""
import csv, hashlib, pathlib, zipfile, re, json, collections, stat, sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data'); out=pathlib.Path(__file__).parent
sha=lambda b: hashlib.sha256(b).hexdigest()
gitblob=lambda b: hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
patterns={
 'external-network':r'\b(curl|wget|fetch\(|requests\.(get|post)|https?://|urllib\.request)\b',
 'shell-or-exec':r'\b(subprocess|exec\(|eval\(|child_process|os\.system|bash\s+-c|shell=True)\b',
 'destructive-or-write':r'\b(rm\s+-rf|git\s+(push|reset|clean)|DROP\s+TABLE|DELETE\s+FROM|chmod|sudo)\b',
 'secrets-or-env':r'\b(API_KEY|ACCESS_TOKEN|SECRET_KEY|credentials|process\.env|os\.environ)\b',
 'delegation':r'\b(subagents?|fan.out|parallel|Task\(|Agent\()\b',
 'approval':r'\b(approval|authoriz(?:e|ation)|permission|consent)\b',
 'termination':r'\b(timeout|deadline|budget|limit|cancel|bounded|max(?:imum)?)\b',
 'runtime-validation':r'\b(schema|validate|validation|zod|pydantic)\b',
 'identity':r'\b(tenant|principal|generation|identity|account.scope|session.scope)\b',
 'recovery':r'\b(idempoten\w*|rollback|reconcil\w*|recover\w*|retry|checkpoint)\b',
 'verification':r'\b(verify|verification|evidence|test|assert)\b',
}
compiled={k:re.compile(v,re.I) for k,v in patterns.items()}
text_ext={'.md','.txt','.json','.yaml','.yml','.py','.sh','.js','.ts','.tsx','.go','.toml','.css','.html','.jsonc','.cjs','.mjs','.cmd','.cff','.template','.tsv'}
seen={}; archive_rows=[]; file_rows=[]; skills=[]; hazards=[]; counts=collections.Counter(); total=0
manual={('megapowers-0.34.0-v1.zip','orchestrating'),('megapowers-0.34.0-v1.zip','safe-effects'),('megapowers-0.34.0-v1.zip','independent-review'),('Skills For Real Engineers-1.2.3-v1.zip','code-review'),('opencode subagents-0.1.3-v1.zip','delegate-to-opencode'),('Agent Evaluation-0.1.0-v1.zip','agent-outcomes-check'),('Arxitect-1.1.1-v2.zip','architect'),('skill.zip','independent-technical-auditor')}
for p in sorted(root.iterdir(),key=lambda p:(p.name.replace(' (1)',''), ' (1)' in p.name)):
 if not p.is_file() or p.name not in {'Independent Audit Report.md','bootstrap_weaverlaw_skills.py'} and p.suffix!='.zip':continue
 # Exclude generated output archives on later reruns.
 if p.name.startswith('WeaverIT') or p.name=='weaver-it.zip':continue
 b=p.read_bytes(); h=sha(b); dup=seen.get(h,''); archive_rows.append({'file':p.name,'sha256':h,'bytes':len(b),'duplicate_of':dup,'evidence':'Independently Measured'})
 if dup:continue
 seen[h]=p.name
 if p.suffix=='.zip':
  with zipfile.ZipFile(p) as z:
   infos=[i for i in z.infolist() if not i.is_dir()]; names=collections.Counter(i.filename for i in infos)
   for i in infos:
    n=i.filename; q=pathlib.PurePosixPath(n); issues=[]
    if q.is_absolute() or '..' in q.parts or '\\' in n or re.match(r'^[A-Za-z]:',n):issues.append('unsafe-path')
    if stat.S_ISLNK(i.external_attr>>16):issues.append('symlink')
    if names[n]>1:issues.append('duplicate-member-name')
    if i.flag_bits&1:issues.append('encrypted')
    if i.file_size>20_000_000:issues.append('size-limit')
    if issues:hazards.append({'archive':p.name,'member':n,'signals':issues})
    if any(x in issues for x in ('encrypted','size-limit')):continue
    data=z.read(i) # validates ZIP CRC
    h1=sha(data); h2=sha(z.read(i)); assert h1==h2
    ext=q.suffix.lower(); is_skill=q.name=='SKILL.md'; is_text=ext in text_ext or q.name.startswith(('LICENSE','README','AGENTS','CHANGELOG'))
    # Logs and evidence payloads are hashed only; avoid reading private incident data semantically.
    if ext=='.log' or (p.name=='audit-handoff.zip' and ext not in {'.py','.sh','.md'}):is_text=False
    s=data.decode('utf-8','replace') if is_text else ''
    flags={k:len(rx.findall(s)) for k,rx in compiled.items()} if is_text else {}
    row={'archive':p.name,'member':n,'bytes':len(data),'sha256':h1,'computed_git_blob_sha1':gitblob(data),'reread_match':True,'crc_checked':True,'type':ext or '(none)','lines':len(s.splitlines()) if is_text else '', 'review':'lexical screening only' if is_text else 'hash only','evidence':'Independently Measured','signals':'; '.join(f'{k}:{v}' for k,v in flags.items() if v)}
    file_rows.append(row); counts[ext]+=1; total+=len(data)
    if is_skill:
     fm=s.split('---',2)[1] if s.startswith('---') and s.count('---')>=2 else ''
     name=re.search(r'(?m)^name:\s*[\"\']?([^\n\"\']+)',fm); name=name.group(1).strip() if name else q.parent.name or 'root-skill'
     desc=re.search(r'(?m)^description:\s*(.*)',fm); desc=desc.group(1).strip() if desc else ''
     headings=' | '.join(x.strip('# ').strip()[:130] for x in s.splitlines() if re.match(r'^#{1,3} ',x))[:1400]
     if p.name.startswith(('Legal','legal')):decision='segregate legal/connector scope; do not enable in IT core'
     elif name in {'independent-technical-auditor'}:decision='retain methodology as reference; independent execution unverified'
     elif name in {'orchestrating','safe-effects','independent-review','agent-outcomes-check','code-review','architect','delegate-to-opencode'}:decision='adapt selected principles; require host controls'
     elif name in {'tdd','test-driven-development','test-first-implementation','systematic-debugging','diagnose','diagnosing-bugs','verify-and-finish','verification-before-completion'}:decision='consolidate into one lifecycle policy'
     elif re.search(r'install|update|uninstall|commit|ship|push|autonomous|afk|remote|memory|handoff|timesheet',name):decision='quarantine until specific permission and host checks'
     else:decision='candidate specialist; not admitted pending semantic/license review'
     skills.append({'archive':p.name,'path':n,'name':name,'bytes':len(data),'lines':len(s.splitlines()),'sha256':h1,'description_first_line':desc[:1000],'headings':headings,'signals':row['signals'],'disposition':decision,'review':'selected direct reading' if (p.name,name) in manual else 'lexical screening only','evidence':'Source Verified for recorded text; disposition is recommendation, not validated behavior'})
 else:
  s=b.decode('utf8','replace'); file_rows.append({'archive':'standalone','member':p.name,'bytes':len(b),'sha256':h,'computed_git_blob_sha1':gitblob(b),'reread_match':sha(p.read_bytes())==h,'crc_checked':'N/A','type':p.suffix,'lines':len(s.splitlines()),'review':'lexical screening only','evidence':'Independently Measured','signals':'; '.join(f'{k}:{len(rx.findall(s))}' for k,rx in compiled.items() if rx.search(s))})
byname=collections.Counter(x['name'] for x in skills)
for r in skills:r['same_name_entrypoints']=byname[r['name']]
def write(name,rows):
 with (out/name).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
write('intake.csv',archive_rows);write('file-ledger.csv',file_rows);write('skill-ledger.csv',skills)
summary={'mounted_files':len(archive_rows),'unique_inputs':len(seen),'unique_archives':sum(p.endswith('.zip') for p in seen.values()),'archive_members':len(file_rows)-2,'skill_entrypoints':len(skills),'skill_entrypoint_bytes':sum(x['bytes'] for x in skills),'skill_entrypoint_max_bytes':max(x['bytes'] for x in skills),'skill_entrypoints_over_500_lines':sum(x['lines']>500 for x in skills),'distinct_skill_names':len(byname),'overlapping_skill_names':{k:v for k,v in byname.items() if v>1},'archive_uncompressed_bytes':total,'archive_structure_signals':hazards,'extensions':dict(counts),'note':'SHA256 and Git blob SHA1 calculated from local bytes; no comparison with authoritative remote Git tree. Lexical signals are neither findings nor proof of absence.'}
(out/'inventory-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
