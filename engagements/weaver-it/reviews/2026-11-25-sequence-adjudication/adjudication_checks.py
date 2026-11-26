"""Read-only target inspection and wholly synthetic review probes."""
from pathlib import Path
import importlib.util, json, sys, sqlite3, threading
R=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
out={}
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def observe(fn):
 try:return {'return':fn()}
 except BaseException as e:return {'exception':type(e).__name__,'message':str(e)}
T={'principal':'synthetic','workspace':'synthetic','generation':1}
for tag,path in [('v0.1.0',R/'baseline/weaver-it/scripts/kernel.py'),('candidate',R/'candidate/kernel.py')]:
 k=load('k_'+tag.replace('.','_'),path)
 def res():
  d={'status':'complete','summary':'fixture','evidence':['fixture:1'],'unknowns':[]}
  if tag=='v0.1.0':d.update(ticket=dict(T),agent='engineering')
  return d
 rr={}
 for n,changes,expected in [('empty_evidence',{'evidence':[]},'engineering'),('nonstring_evidence',{'evidence':[7]},'engineering'),('oversized_evidence',{'evidence':['a'*262144]},'engineering'),('unknown_expected_agent',{},'unknown'),('mismatched_expected_agent',{},'security')]:
  rr[n]=observe(lambda changes=changes,expected=expected:k.accept_result(T,T,{**res(),**changes},expected))
 rr['nonbool_route_flag']=observe(lambda:k.route(['engineering'],'yes',False))
 rr['reviewer_as_primary']=observe(lambda:k.route(['independent-audit'],True,False))
 class Explosive:
  def __eq__(self,other):raise RuntimeError('synthetic equality error')
 rr['native_status_type_order']=observe(lambda:k.accept_result(T,T,{**res(),'status':Explosive()},'engineering'))
 rr['review_gate_present']=hasattr(k,'review_gate')
 if hasattr(k,'review_gate'):
  rr['distinct_selfasserted_review_ids']=observe(lambda:k.review_gate('builder','someone-else','approve',[]))
  rr['native_verdict_type_order']=observe(lambda:k.review_gate('builder','someone-else',Explosive(),[]))
 rr['duplicate_result']=observe(lambda:[k.accept_result(T,T,res(),'engineering') for _ in range(2)])
 rr['surrogate_summary']=observe(lambda:k.accept_result(T,T,{**res(),'summary':'\ud800'},'engineering'))
 rr['summary_utf8_bytes']={'accepted':k.accept_result(T,T,{**res(),'summary':'\U0001f600'*8000},'engineering'),'bytes':len(('\U0001f600'*8000).encode())}
 out[tag]=rr
# Demonstrate SQLite transaction-state handling, not a product store implementation.
sql=[]
for mode in ['DELETE','WAL']:
 p=R/('synthetic-sqlite-'+mode.lower()+'.db')
 if p.exists(): raise RuntimeError('Refuse to reuse synthetic database')
 writer=sqlite3.connect(p,autocommit=True,timeout=0)
 reader=sqlite3.connect(p,autocommit=True,timeout=0)
 contender=sqlite3.connect(p,autocommit=True,timeout=0)
 actualmode=writer.execute('PRAGMA journal_mode='+mode).fetchone()[0]
 writer.execute('PRAGMA synchronous=EXTRA')
 writer.execute('CREATE TABLE counter(id INTEGER PRIMARY KEY, value INTEGER NOT NULL)')
 writer.execute('INSERT INTO counter VALUES(1,0)')
 reader.execute('BEGIN');reader.execute('SELECT value FROM counter').fetchall()
 writer.execute('BEGIN IMMEDIATE');writer.execute('UPDATE counter SET value=value+1 WHERE id=1')
 d={'journal_mode':actualmode,'synchronous':writer.execute('PRAGMA synchronous').fetchone()[0]}
 for name,conn,statement in [('contender_begin',contender,'BEGIN IMMEDIATE'),('writer_commit',writer,'COMMIT')]:
  try:conn.execute(statement);d[name]={'result':'ok','in_transaction':conn.in_transaction}
  except sqlite3.Error as e:d[name]={'error':e.sqlite_errorname,'in_transaction':conn.in_transaction}
 reader.execute('ROLLBACK')
 if writer.in_transaction:
  writer.execute('COMMIT');d['retry_commit']='ok'
 d['final_value']=writer.execute('SELECT value FROM counter').fetchone()[0]
 sql.append(d)
 for conn in [reader,contender,writer]:conn.close()
out['sqlite']={'version':sqlite3.sqlite_version,'experiments':sql,'scope':'Synthetic transaction behavior only; no process-crash or power-loss durability test.'}
(R/'adjudication-checks.json').write_text(json.dumps(out,indent=2,ensure_ascii=True)+'\n')
print(json.dumps(out,indent=2,ensure_ascii=True))
