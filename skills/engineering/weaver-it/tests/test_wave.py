import pathlib,sys,unittest,asyncio
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from weaver_wave import run_wave
class WaveTests(unittest.IsolatedAsyncioTestCase):
 def setUp(self):
  self.ticket={'principal':'synthetic-a','workspace':'test','generation':1}; self.state=self.ticket.copy()
 def current(self): return self.state.copy()
 def result(self,agent): return {'ticket':self.ticket.copy(),'agent':agent,'status':'complete','summary':'synthetic result','evidence':['fixture:1'],'unknowns':[]}
 async def test_valid(self):
  async def adapter(agent): return self.result(agent)
  r=await run_wave(self.ticket,self.current,['engineering','security'],adapter,timeout=1)
  self.assertEqual([x['status'] for x in r],['unverified-result','unverified-result'])
 async def test_stale(self):
  async def adapter(agent):
   self.state['generation']=2
   return self.result(agent)
  r=await run_wave(self.ticket,self.current,['engineering'],adapter,timeout=1)
  self.assertEqual(r,[{'agent':'engineering','status':'stale-discarded'}])
 async def test_error_and_bad_payload(self):
  async def adapter(agent):
   if agent=='engineering': raise RuntimeError('synthetic sensitive detail')
   return {'garbage':True}
  r=await run_wave(self.ticket,self.current,['engineering','security'],adapter,timeout=1)
  self.assertEqual(r,[{'agent':'engineering','status':'failed'},{'agent':'security','status':'invalid-result'}])
 async def test_timeout(self):
  async def adapter(agent): await asyncio.sleep(1)
  r=await run_wave(self.ticket,self.current,['engineering'],adapter,timeout=0.001)
  self.assertEqual(r,[{'agent':'engineering','status':'timeout'}])
 async def test_no_dispatch_on_stale_start(self):
  self.state['generation']=3
  async def adapter(agent): self.fail('must not dispatch')
  r=await run_wave(self.ticket,self.current,['engineering'],adapter,timeout=1)
  self.assertEqual(r,[{'agent':'engineering','status':'stale-discarded'}])
 async def test_bound(self):
  async def adapter(agent): self.fail('must not dispatch')
  with self.assertRaises(ValueError):await run_wave(self.ticket,self.current,['engineering','security','data','architecture'],adapter,timeout=1)
