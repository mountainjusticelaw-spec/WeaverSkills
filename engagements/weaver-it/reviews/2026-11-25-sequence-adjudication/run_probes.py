"""Auditor-authored synthetic probes; imports unchanged candidate source bytes."""
from pathlib import Path
import sys, asyncio, hashlib, json, time, tracemalloc, gc, subprocess, threading, collections
BASE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(BASE/'candidate'))
import kernel as k
from weaver_wave import run_wave
T={'principal':'synthetic-a','workspace':'synthetic-space','generation':1}
ROLES=['engineering','security','data']
rows=[]
def record(i, expected, actual, verdict, limitation=''):
    rows.append({'id':i,'classification':'Independently Measured','expected':expected,'actual':actual,'verdict':verdict,'limitation':limitation})
def payload_result():
    return {'status':'complete','summary':'synthetic-only result','evidence':['fixture:1'],'unknowns':[]}
def action(target='synthetic/file',effect='external-write'):
    cap={'tool':'synthetic-tool','target':target,'environment':'synthetic','effect':effect}
    b=json.dumps(cap,sort_keys=True,separators=(',',':')).encode()
    return {**cap,'payload_sha256':hashlib.sha256(b).hexdigest()},cap
def approval(a, ident, ticket=None):
    return {'ticket':dict(ticket or T),'action':a,'expires_at':100,'approval_id':ident}
def decision(a,c,p,ticket=None):
    t=ticket or T
    return k.authorize(t,dict(t),a,c,p,1)
def captured(call):
    try:return {'return':call()}
    except BaseException as e:return {'exception':type(e).__name__,'message':str(e)}
async def waves():
    count=0
    async def adapter(agent):
        nonlocal count
        count+=1
        return payload_result()
    b=k.Budget(); groups=[]
    for _ in range(5):
        r=await run_wave(T,lambda:dict(T),ROLES,adapter,b,timeout=1)
        groups.append([x['status'] for x in r])
    record('B01','At most 12 actual adapter calls over five waves sharing one Budget',{'adapter_calls':count,'budget_used':b.used(),'wave_statuses':groups},'PASS' if count==12 and b.used()==12 else 'FAIL','Each wave requests 3 implementation roles plus an automatically appended auditor.')
    count=0
    for _ in range(5):await run_wave(T,lambda:dict(T),ROLES,adapter,k.Budget(),timeout=1)
    record('B02','A fresh Budget must not reset the same run, as REMEDIATION.md claims',{'same_ticket':True,'waves':5,'adapter_calls':count,'separate_budget_instances':5},'FAIL' if count>12 else 'PASS','There is no run identifier or trusted run-to-budget registry in this API.')
    count=0; active=0; peak=0; impl=0; peak_impl=0; review=0; peak_review=0
    entered=asyncio.Event(); release=asyncio.Event(); b=k.Budget()
    async def held(agent):
        nonlocal active,peak,count,impl,peak_impl,review,peak_review
        count+=1;active+=1;peak=max(peak,active)
        if agent=='independent-audit':review+=1;peak_review=max(peak_review,review)
        else:impl+=1;peak_impl=max(peak_impl,impl)
        if count==12:entered.set()
        try:await release.wait();return payload_result()
        finally:
            active-=1
            if agent=='independent-audit':review-=1
            else:impl-=1
    tasks=[asyncio.create_task(run_wave(T,lambda:dict(T),ROLES,held,b,timeout=1)) for _ in range(3)]
    all_entered=False
    try:await asyncio.wait_for(entered.wait(),0.5);all_entered=True
    finally:release.set()
    rs=await asyncio.gather(*tasks)
    record('B03','Shared run limit of 3 implementation workers and at most 1 reviewer, even across overlapping waves',{'peak_all':peak,'peak_implementation':peak_impl,'peak_reviewers':peak_review,'adapter_calls':count,'budget_used':b.used(),'all_entered_before_release':all_entered,'statuses':[[x['status'] for x in r] for r in rs]},'FAIL' if peak_impl>3 or peak_review>1 else 'PASS','Same-event-loop synthetic concurrency, not production capacity; per-wave 3+1 limits are distinct from run-level limits.')
    events=[]
    async def late(agent):
        try:await asyncio.sleep(10)
        except asyncio.CancelledError:
            events.append({'agent':agent,'cancelled':True})
            await asyncio.sleep(0.03)
            return payload_result()
    start=time.perf_counter();r=await run_wave(T,lambda:dict(T),['engineering'],late,k.Budget(),timeout=.005);ms=(time.perf_counter()-start)*1000
    record('B04','Discard results returned after the monotonic deadline even when cancellation is suppressed',{'requested_timeout_ms':5,'elapsed_ms':ms,'results':r,'worker_events':events},'PASS' if all(x['status']=='timeout' for x in r) else 'FAIL','PASS concerns result rejection only. Elapsed duration demonstrates no hard return-time bound.')
    state=dict(T)
    async def switch(agent):state['generation']=2;await asyncio.sleep(0);return payload_result()
    r=await run_wave(T,lambda:dict(state),['engineering'],switch,k.Budget(),timeout=1)
    record('B05','Reject results after identity generation changes across await',{'results':r},'PASS' if all(x['status']=='stale-discarded' for x in r) else 'FAIL','Trusted current() callback assumption; no authenticated identity authority.')
    r0=payload_result();r0['evidence']=[]
    r1=payload_result();r1['evidence']=[{'unvalidated':'mapping'},None,7];r1['unknowns']=[{'nested':['data']}]
    r2=payload_result();r2['evidence']=['x'*262144]
    checks={'complete_without_evidence':k.accept_result(T,T,r0,'engineering'),'nonstring_elements':k.accept_result(T,T,r1,'engineering'),'one_262144_character_evidence_item':k.accept_result(T,T,r2,'engineering'),'unknown_expected_agent':k.accept_result(T,T,payload_result(),'not-a-role')}
    record('B06','Reject empty complete evidence, nonstring/oversized evidence and invalid worker identities',checks,'FAIL' if any(checks.values()) else 'PASS','All payload values except the later hostile-object probes can be represented in JSON.')
    shared={'x':'before'}
    async def aliased(agent):r=payload_result();r['evidence']=[shared];return r
    r=await run_wave(T,lambda:dict(T),['engineering'],aliased,k.Budget(),timeout=1);shared['x']='after'
    record('B07','Accepted result evidence must not mutate through retained adapter aliases',{'published_nested_value_after_source_mutation':r[0]['result']['evidence'][0]['x']},'FAIL' if r[0]['result']['evidence'][0]['x']=='after' else 'PASS','The result only shallow-copies evidence lists.')
    class Explodes:
        def __eq__(self,other):raise RuntimeError('synthetic equality failure')
    r=payload_result();r['status']=Explodes()
    observed=captured(lambda:k.accept_result(T,T,r,'engineering'))
    record('B08','Validate status primitive type before comparisons; reject without uncontrolled exception',observed,'FAIL' if 'exception' in observed else 'PASS','Python-native object probe, not an ordinary JSON-decoded status.')
    started=asyncio.Event();release=asyncio.Event();finished=asyncio.Event();was_cancelled=False
    async def fault_and_sibling(agent):
        nonlocal was_cancelled
        if agent=='engineering':
            await started.wait();r=payload_result();r['status']=Explodes();return r
        started.set()
        try:await release.wait();finished.set();return payload_result()
        except asyncio.CancelledError:was_cancelled=True;raise
    try:
        await run_wave(T,lambda:dict(T),['engineering'],fault_and_sibling,k.Budget(),timeout=1)
        exc=None
    except BaseException as e:exc=type(e).__name__
    active_after=started.is_set() and not finished.is_set() and not was_cancelled
    release.set();await asyncio.wait_for(finished.wait(),.5);await asyncio.sleep(0)
    record('B09','An exceptional wave exit must cancel/join or explicitly account for its sibling workers',{'wave_exception':exc,'sibling_active_at_wave_exception':active_after,'sibling_completed_after_exception':finished.is_set(),'sibling_cancelled':was_cancelled},'FAIL' if active_after else 'PASS','Controlled synthetic sibling; no actual external effect.')
    async def cancel(agent):raise asyncio.CancelledError('synthetic cancellation')
    try:await run_wave(T,lambda:dict(T),['engineering'],cancel,k.Budget(),timeout=1);ex=None
    except BaseException as e:ex=type(e).__name__
    record('B10','Cancellation needs a documented outer lifecycle controller and terminal-state accounting',{'exception':ex},'GAP','Cancellation propagation itself may be correct at the framework level; the outer recovery controller is absent.')
    routes={name:captured(call) for name,call in {
      'unhashable_role':lambda:k.route([{}]),
      'string_review_flag':lambda:k.route(['engineering'],include_review='yes'),
      'unknown_force_argument':lambda:k.route(['engineering'],force=object()),
      'reviewer_as_primary':lambda:k.route(['independent-audit']),
    }.items()}
    record('B11','Malformed routes fail with controlled validation errors and review flags use strict bool types',routes,'FAIL')
    state2=dict(T);calls=0
    def flapping_current():
        nonlocal calls
        calls+=1
        return dict(T) if calls==1 else {**T,'generation':2}
    b=k.Budget();r=await run_wave(T,flapping_current,['engineering'],adapter,b,timeout=1)
    record('B12','No effectful dispatch after stale eligibility; reserved and actually launched counts must be distinguishable',{'budget_used':b.used(),'results':r},'GAP','Reservations are consumed before the second eligibility check; conservative accounting, not excess dispatch.')

asyncio.run(waves())
a,c=action();p=approval(a,'reuse-1');r1=decision(a,[c],p);r2=decision(a,[c],p)
record('B13','One approval ID authorizes at most one plan in the same process',{'first':r1,'second':r2},'PASS' if (r1,r2)==('approved-plan-only','approval-required') else 'FAIL','In-memory plan consumption only, not durable exactly-once execution.')
a,c=action();p=approval(a,'alias-1');old=p['action']['payload_sha256'];a['target']='synthetic/second-file';cap={i:a[i] for i in k.CAP_KEYS};a['payload_sha256']=hashlib.sha256(json.dumps(cap,sort_keys=True,separators=(',',':')).encode()).hexdigest();r=decision(a,[c,cap],p)
record('B14','Mutation of an approved action through a shared alias must not change the approved operation',{'shared_alias':p['action'] is a,'initial_digest':old,'mutated_digest':a['payload_sha256'],'new_target':a['target'],'decision':r},'FAIL' if r=='approved-plan-only' else 'PASS','Both targets are capability-allowed; this isolates the missing approval snapshot, not capability bypass.')
a,c=action();p=approval(a,'corrupt-hash');a['payload_sha256']='b'*64;r=decision(a,[c],p)
record('B15','Reject arbitrary/noncanonical digest',{'decision':r},'PASS' if r=='deny-invalid' else 'FAIL')
a,c=action();p=approval(a,'rewrite-id-1');r1=decision(a,[c],p);p['approval_id']='rewrite-id-2';r2=decision(a,[c],p)
record('B16','A caller must not mint new approval authority merely by changing the receipt ID',{'first':r1,'changed_id_decision':r2},'GAP','Caller-authenticated state is a documented prerequisite; the standalone function does not implement it.')
a,c=action();p=approval(a,'expired');at=k.authorize(T,T,a,[c],p,100);before=k.authorize(T,T,a,[c],p,99)
record('B17','Approval expiration is rejected at the exact expiry boundary',{'at_expiry':at,'before_expiry':before},'PASS' if at=='approval-required' and before=='approved-plan-only' else 'FAIL','The clock value is caller-supplied; trusted time remains a host responsibility.')
a,c=action();p=approval(a,'restart-id');first=decision(a,[c],p)
child="import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,sys.argv[1]);import kernel as k;t,a,c,p=json.loads(sys.stdin.read());print(k.authorize(t,t,a,[c],p,1))"
cp=subprocess.run([sys.executable,'-B','-c',child,str(BASE/'candidate')],input=json.dumps([T,a,c,p]),text=True,capture_output=True,timeout=5,check=True)
record('B18','A consumed approval must remain consumed across process restart for durable single-use guarantees',{'first_process':first,'fresh_process':cp.stdout.strip()},'FAIL' if cp.stdout.strip()=='approved-plan-only' else 'PASS','Durability is explicitly excluded by this reference implementation.')
a,c=action();pa=approval(a,'shared-cross-principal');first=decision(a,[c],pa);tb={**T,'principal':'synthetic-b'};pb=approval(dict(a),'shared-cross-principal',tb);second=decision(dict(a),[c],pb,tb)
record('B19','Independent principal-scoped approval IDs must not interfere unless globally unique IDs are an enforced contract',{'principal_a':first,'principal_b_same_id':second},'GAP','Global ID-only tracking has no principal/workspace namespace; global uniqueness authority is absent.')
mem=[]
for n in (10,1000,10000,100000):
    x={f'unexpected-{i}':i for i in range(n)}
    k.authorize(T,T,x,[],None,1)
    tracemalloc.start();tracemalloc.reset_peak();r=k.authorize(T,T,x,[],None,1);cur,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
    mem.append({'unexpected_keys':n,'decision':r,'current_bytes':cur,'peak_bytes':peak})
record('B20','Reject 100000 unexpected keys before key-set allocation',mem,'PASS' if all(m['decision']=='deny-invalid' for m in mem) and mem[-1]['peak_bytes']<=mem[0]['peak_bytes']+4096 else 'FAIL','Input dictionaries constructed before tracing; this tests validator allocation, not JSON ingress allocation.')
# Retained-state allocation uses the real authorize path. Preexisting IDs are distinct.
retained=[];start_count=len(k._used_approvals);a,c=action();gc.collect();tracemalloc.start()
for i in range(10000):
    assert decision(a,[c],approval(a,f'retention-{i:05}'))=='approved-plan-only'
    if i+1 in (10,1000,10000):
        cur,peak=tracemalloc.get_traced_memory();retained.append({'new_approvals':i+1,'set_size':len(k._used_approvals),'current_bytes':cur,'peak_bytes':peak})
tracemalloc.stop()
record('B21','Long-lived used-approval storage has explicit cardinality, eviction and expiry policy',{'initial_set_size':start_count,'measurements':retained},'FAIL','Finite synthetic retained-state test, not endurance or RSS; no expiry/eviction path exists in source.')
# Controlled thread interleaving at the source check/add boundary; code bytes unchanged.
def forced_thread_race(kind):
    barrier=threading.Barrier(2);out=[];errors=[]
    if kind=='budget':
        b=k.Budget()
        for _ in range(11):b.reserve()
        target_line=76;target_name='reserve';call=b.reserve
    else:
        a,c=action();p=approval(a,'forced-race-id');target_line=48;target_name='authorize';call=lambda:decision(a,[c],p)
    def trace(frame,event,arg):
        if event=='line' and frame.f_code.co_filename==k.__file__ and frame.f_code.co_name==target_name and frame.f_lineno==target_line:
            barrier.wait(timeout=2)
        return trace
    def worker():
        sys.settrace(trace)
        try:out.append(call())
        except BaseException as e:errors.append(type(e).__name__+': '+str(e))
        finally:sys.settrace(None)
    ts=[threading.Thread(target=worker) for _ in range(2)]
    for t in ts:t.start()
    for t in ts:t.join(3)
    return {'results':out,'errors':errors,'threads_alive':sum(t.is_alive() for t in ts),'budget_used':b.used() if kind=='budget' else None}
r=forced_thread_race('budget');record('B22','Atomic reservation must not exceed 12 under cross-thread contenders',r,'FAIL' if r['budget_used'] and r['budget_used']>12 else 'INCONCLUSIVE','Auditor-forced line-trace barrier makes an unsafe interleaving deterministic; not natural-load probability; class explicitly says not thread-safe.')
r=forced_thread_race('approval');record('B23','Atomic single-use consumption permits at most one approval decision',r,'FAIL' if r['results'].count('approved-plan-only')>1 else 'INCONCLUSIVE','Auditor-forced line-trace barrier before set insertion; exact source unchanged; not an asyncio-only race.')
(BASE/'boundary-results.json').write_text(json.dumps(rows,indent=2,ensure_ascii=True)+'\n')
for row in rows:print(json.dumps(row,ensure_ascii=True))
