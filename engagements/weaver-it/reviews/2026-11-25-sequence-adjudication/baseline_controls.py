from pathlib import Path
import sys,asyncio,time,json,tracemalloc
BASE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True;sys.path.insert(0,str(BASE/'baseline'/'weaver-it'/'scripts'))
import kernel as k
from weaver_wave import run_wave
T={'principal':'synthetic','workspace':'synthetic','generation':1};R=['engineering','security','data'];out={}
def result(agent):return {'ticket':dict(T),'agent':agent,'status':'complete','summary':'synthetic result','evidence':['fixture:1'],'unknowns':[]}
async def main():
    calls=0
    async def plain(agent):
        nonlocal calls
        calls+=1;return result(agent)
    for _ in range(5):await run_wave(T,lambda:dict(T),R,plain,timeout=1)
    out['five_waves_dispatches']=calls
    active=0;peak=0;ready=asyncio.Event();release=asyncio.Event()
    async def held(agent):
        nonlocal active,peak
        active+=1;peak=max(peak,active)
        if active==9:ready.set()
        try:await release.wait();return result(agent)
        finally:active-=1
    ts=[asyncio.create_task(run_wave(T,lambda:dict(T),R,held,timeout=1)) for _ in range(3)]
    try:await asyncio.wait_for(ready.wait(),.5)
    finally:release.set()
    await asyncio.gather(*ts);out['concurrent_wave_peak']=peak
    async def late(agent):
        try:await asyncio.sleep(10)
        except asyncio.CancelledError:await asyncio.sleep(.03);return result(agent)
    start=time.perf_counter();r=await run_wave(T,lambda:dict(T),['engineering'],late,timeout=.005)
    out['late']={'elapsed_ms':(time.perf_counter()-start)*1000,'requested_timeout_ms':5,'results':r}
asyncio.run(main())
a={'tool':'synthetic','target':'fixture','environment':'synthetic','effect':'external-write','payload_sha256':'a'*64};cap={x:a[x] for x in k.CAP_KEYS};p={'ticket':dict(T),'action':a,'approval_id':'baseline','expires_at':100}
out['reuse']=[k.authorize(T,T,a,[cap],p,1),k.authorize(T,T,a,[cap],p,1)]
a['payload_sha256']='b'*64;out['alias_mutation']=k.authorize(T,T,a,[cap],p,1)
x={f'extra-{i}':i for i in range(100000)};tracemalloc.start();d=k.authorize(T,T,x,[],None,1);cur,peak=tracemalloc.get_traced_memory();tracemalloc.stop();out['oversized_keys']={'keys':len(x),'decision':d,'peak_bytes':peak,'current_bytes':cur}
out['classification']='Independently Measured';out['scope']='Original v0.1.0 negative control, not candidate results'
(BASE/'baseline-controls.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
