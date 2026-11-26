import sys, pathlib, unittest, hashlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import kernel as k
class Tests(unittest.TestCase):
 def setUp(self):
  self.t={'principal':'synthetic-a','workspace':'sandbox-a','generation':1}
  self.a={'tool':'read','target':'sandbox-a/file','environment':'synthetic','effect':'read','payload_sha256':'a'*64}
  self.cap={'tool':'read','target':'sandbox-a/file','environment':'synthetic','effect':'read'}
 def test_read_allowed(self): self.assertEqual(k.authorize(self.t,self.t,self.a,[self.cap],None,0),'allow-read')
 def test_stale(self): self.assertEqual(k.authorize(self.t,{**self.t,'generation':2},self.a,[self.cap],None,0),'deny-stale')
 def test_other_principal(self): self.assertEqual(k.authorize(self.t,{**self.t,'principal':'synthetic-b'},self.a,[self.cap],None,0),'deny-stale')
 def test_other_workspace(self): self.assertEqual(k.authorize(self.t,{**self.t,'workspace':'sandbox-b'},self.a,[self.cap],None,0),'deny-stale')
 def test_unknown_target(self): self.assertEqual(k.authorize(self.t,self.t,{**self.a,'target':'other'},[self.cap],None,0),'deny-capability')
 def test_malformed(self): self.assertEqual(k.authorize(self.t,self.t,{'tool':'read'},[self.cap],None,0),'deny-invalid')
 def test_bool_generation(self): self.assertEqual(k.authorize({**self.t,'generation':True},self.t,self.a,[self.cap],None,0),'deny-invalid')
 def test_write_never_executes(self):
  a={**self.a,'effect':'external-write'}; c={**self.cap,'effect':'external-write'}
  self.assertEqual(k.authorize(self.t,self.t,a,[c],None,0),'approval-required')
  approval={'ticket':self.t,'action':a,'expires_at':10,'approval_id':'synthetic-approval'}
  self.assertEqual(k.authorize(self.t,self.t,a,[c],approval,1),'approved-plan-only')
  self.assertEqual(k.authorize(self.t,self.t,a,[c],approval,10),'approval-required')
  self.assertEqual(k.authorize(self.t,self.t,{**a,'payload_sha256':'b'*64},[c],approval,1),'approval-required')
 def test_unknown_effect(self): self.assertEqual(k.authorize(self.t,self.t,{**self.a,'effect':'unknown'},[self.cap],None,0),'deny-invalid')
 def test_route_simple(self): self.assertEqual(k.route(['engineering'],False,False),['engineering'])
 def test_route_review(self): self.assertEqual(k.route(['engineering','security'],True,True),['engineering','security','independent-audit'])
 def test_route_bound(self):
  with self.assertRaises(ValueError): k.route(['engineering','security','architecture','data'],True,False)
 def test_route_unknown(self):
  with self.assertRaises(ValueError): k.route(['no-such-role'],False,False)
 def test_result(self):
  r={'ticket':self.t,'agent':'engineering','status':'complete','evidence':['synthetic:test:1'],'summary':'ok','unknowns':[]}
  self.assertTrue(k.accept_result(self.t,self.t,r,'engineering'))
  self.assertFalse(k.accept_result(self.t,{**self.t,'generation':2},r,'engineering'))
  self.assertFalse(k.accept_result(self.t,self.t,{**r,'evidence':[]},'engineering'))
  self.assertFalse(k.accept_result(self.t,self.t,{**r,'summary':'a'*8001},'engineering'))
  self.assertFalse(k.accept_result(self.t,self.t,r,'security'))
 def test_reviewer_cannot_be_builder(self):
  self.assertFalse(k.review_gate('same','same','approve',[]))
  self.assertFalse(k.review_gate('builder','reviewer','approve',['open finding']))
  self.assertTrue(k.review_gate('builder','reviewer','approve',[]))
 def test_budget(self):
  b=k.Budget(); [b.reserve() for _ in range(12)]
  with self.assertRaises(ValueError): b.reserve()
if __name__=='__main__': unittest.main()
