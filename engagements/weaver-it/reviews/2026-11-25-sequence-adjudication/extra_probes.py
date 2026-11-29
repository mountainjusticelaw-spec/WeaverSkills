import asyncio, json, pathlib, sys
P=pathlib.Path(__file__).parent;sys.path.insert(0,str(P/'snapshot/WeaverIT/weaver-it/scripts'))
import kernel as k
from weaver_wave import run_wave
T={'principal':'synthetic-a','workspace':'synthetic-w','generation':1}
C={'tool':'fixture','target':'fixture','environment':'synthetic','effect':'external-write'};A={**C,'payload_sha256':'a'*64}
R=lambda agent='engineering':{'ticket':T.copy(),'agent':agent,'status':'complete','evidence':['fixture:1'],'summary':'synthetic','unknowns':[]}
rows=[]
def probe(name,fn):
 try:rows.append({'case':name,'actual':fn()})
 except Exception as e:rows.append({'case':name,'exception':type(e).__name__,'detail':str(e)})
class Explosive:
 def __eq__(self, other):raise RuntimeError('synthetic equality failure')
probe('agent object equality raises before type check',lambda:k.accept_result(T,T,{**R(),'agent':Explosive()},'engineering'))
probe('status object equality raises before type check',lambda:k.accept_result(T,T,{**R(),'status':Explosive()},'engineering'))
probe('verdict object equality raises',lambda:k.review_gate('a','b',Explosive(),[]))
probe('lone surrogate summary accepted',lambda:k.accept_result(T,T,{**R(),'summary':'\ud800'},'engineering'))
probe('negative time accepted for synthetic approval',lambda:k.authorize(T,T,A,[C],{'ticket':T,'action':A,'expires_at':0,'approval_id':'fixture'},-1))
probe('result replay',lambda:[k.accept_result(T,T,R(),'engineering') for _ in range(2)])
probe('documented handoff extra scope and next_action',lambda:k.accept_result(T,T,{**R(),'scope':'fixture','next_action':'none'},'engineering'))
probe('nonmatching capability target',lambda:k.authorize(T,T,{**A,'target':'other'},[C],None,0))
probe('huge integer time',lambda:k.authorize(T,T,A,[C],None,10**400))
async def main():
 async def adapter(a):return {**R(a),'status':Explosive()}
 try:rows.append({'case':'wave malformed object status','actual':await run_wave(T,lambda:T.copy(),['engineering'],adapter,timeout=1)})
 except Exception as e:rows.append({'case':'wave malformed object status','exception':type(e).__name__,'detail':str(e)})
 async def cancels(a):raise asyncio.CancelledError()
 try:rows.append({'case':'adapter self cancellation','actual':await run_wave(T,lambda:T.copy(),['engineering'],cancels,timeout=1)})
 except asyncio.CancelledError:rows.append({'case':'adapter self cancellation','exception':'CancelledError'})
 state=T.copy(); release=asyncio.Event(); sibling_started=asyncio.Event(); completed=asyncio.Event()
 async def mixed(a):
  if a=='engineering':await sibling_started.wait(); return {**R(a),'status':Explosive()}
  sibling_started.set();await release.wait();completed.set();return R(a)
 try: await run_wave(T,lambda:state.copy(),['engineering','security'],mixed,timeout=1)
 except Exception as e:
  before=completed.is_set();release.set();await asyncio.wait_for(completed.wait(),1);rows.append({'case':'wave exception leaves sibling running','exception':type(e).__name__,'sibling_completed_at_exception':before,'sibling_completed_after_wave_exception':completed.is_set()})
asyncio.run(main())
(P/'evidence/extra-probes.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
