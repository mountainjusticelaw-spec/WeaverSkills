"""Builder-run microbenchmark, sequential and in-process; no capacity claims."""
import sys,pathlib,time,statistics,json,platform,tracemalloc,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from kernel import authorize
T={'principal':'synthetic','workspace':'synthetic','generation':1}
A={'tool':'read','target':'fixture','environment':'synthetic','effect':'read','payload_sha256':'a'*64}
C={k:v for k,v in A.items() if k!='payload_sha256'}
rows=[]
for n in (1,16,64):
 caps=[{**C,'target':str(i)} for i in range(n-1)]+[C]
 for i in range(1000): assert authorize(T,T,A,caps,None,0)=='allow-read'
 samples=[]
 for i in range(5000):
  start=time.perf_counter_ns(); res=authorize(T,T,A,caps,None,0); elapsed=time.perf_counter_ns()-start
  assert res=='allow-read'; samples.append(elapsed/1000)
 v=sorted(samples); p=lambda q:v[math.ceil(q*len(v))-1]
 tracemalloc.start()
 for i in range(1000): assert authorize(T,T,A,caps,None,0)=='allow-read'
 cur,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
 rows.append(dict(capabilities=n,samples=len(v),mean_us=statistics.mean(v),median_us=statistics.median(v),p95_us=p(.95),p99_us=p(.99),variance_us2=statistics.pvariance(v),traced_current_bytes=cur,traced_peak_bytes=peak))
print(json.dumps({'classification':'Developer Reported','python':sys.version,'platform':platform.platform(),'method':'1000 warm-up, 5000 sequential timings per capability count, separate 1000-call tracemalloc; no service, network or concurrency; builder-run','results':rows},indent=2))
