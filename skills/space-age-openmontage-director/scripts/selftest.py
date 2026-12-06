#!/usr/bin/env python3
"""Offline regression fixtures for ledger, compilation and delivery evidence."""
import copy,hashlib,json,math,subprocess,tempfile,unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from job_ledger import Ledger
from validate_delivery import validate
from compile_shots import compile_plan
S=Path(__file__).resolve().parent.parent
class Checks(unittest.TestCase):
 def test_profile_catalog_compilation(self):
  catalog=json.loads((S/'assets/cinema-profiles.json').read_text())
  for field,section in [('capture_profile','cameras'),('director_profile','directors'),('cinematographer_profile','cinematographers')]:
   for key,profile in catalog[section].items():
    p=json.loads((S/'assets/shot-plan.example.json').read_text());p['shots'][0][field]=key
    shot=compile_plan(p)['shots'][0]
    self.assertEqual(shot['selected_profiles'][field]['id'],key)
    self.assertIn(profile.get('traits',profile['name']),shot['still_prompt'])
    self.assertTrue(shot['profile_review_required'])
 def test_profile_invalid_and_motion_isolation(self):
  p=json.loads((S/'assets/shot-plan.example.json').read_text());baseline=compile_plan(p)['shots'][0]
  p['shots'][0].update(capture_profile='sony-venice-2',director_profile='wong-kar-wai',cinematographer_profile='roger-deakins')
  result=compile_plan(p)['shots'][0]
  self.assertEqual(result['semantic_motion_prompt'],baseline['semantic_motion_prompt'])
  self.assertEqual(len(result['selected_profiles']),3)
  p['shots'][0]['resolved_style_traits']=['Restrained amber and cool color','Single motivated key, readable face']
  result=compile_plan(p)['shots'][0]
  self.assertNotIn('Step-Printing',result['still_prompt'])
  self.assertNotIn('Handheld Intimacy',result['still_prompt'])
  self.assertIn('readable face',result['still_prompt'])
  self.assertTrue(result['style_traits_resolved'])
  for bad in ['missing',None,{},[]]:
   p['shots'][0]['director_profile']=bad
   with self.assertRaises(ValueError):compile_plan(p)
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.root=Path(self.t.name);self.db=self.root/'jobs.db'
 def tearDown(self):self.t.cleanup()
 def ledger(self):return Ledger(self.db,1)
 def test_terminal_immutable(self):
  l=self.ledger();l.reserve('one','a'*64,.4);l.transition('one','intent');l.transition('one','submitted','remote');l.transition('one','finish','completed',.4,'offline billing fixture')
  with self.assertRaises(ValueError):l.transition('one','intent')
  l.reserve('one','a'*64,.4);self.assertEqual(l.snapshot()['spent_usd'],.4);l.close()
 def test_money_rejects_invalid(self):
  l=self.ledger()
  for x in (-1,float('nan'),float('inf')):
   with self.assertRaises(ValueError):l.reserve('one','a'*64,x)
  l.close()
 def test_unknown_keeps_budget(self):
  l=self.ledger();l.reserve('one','a'*64,.7);l.transition('one','intent');l.transition('one','unknown')
  with self.assertRaises(ValueError):l.reserve('two','b'*64,.4)
  with self.assertRaises(ValueError):l.transition('one','cancel')
  self.assertEqual(l.snapshot()['reserved_usd'],.7);l.close()
 def test_billing_evidence_required(self):
  l=self.ledger();l.reserve('one','a'*64,.7);l.transition('one','intent');l.transition('one','unknown')
  with self.assertRaises(ValueError):l.transition('one','finish','failed',0)
  self.assertEqual(l.snapshot()['reserved_usd'],.7);l.close()
 def test_fingerprint_and_remote_identity(self):
  l=self.ledger();l.reserve('one','a'*64,.3)
  with self.assertRaises(ValueError):l.reserve('one','b'*64,.3)
  l.transition('one','intent');l.transition('one','submitted','a')
  with self.assertRaises(ValueError):l.transition('one','submitted','b')
  l.close()
 def test_resumed_budget(self):
  l=self.ledger();l.close()
  with self.assertRaises(ValueError):Ledger(self.db,2)
 def test_billing_overrun_is_recorded(self):
  l=self.ledger();l.reserve('one','a'*64,.3);l.transition('one','intent');l.transition('one','finish','failed',1.2,'offline billing fixture')
  self.assertTrue(l.snapshot()['over_budget'])
  with self.assertRaises(ValueError):l.reserve('two','b'*64,.01)
  l.close()
 def test_concurrent_reservations(self):
  l=self.ledger();l.close()
  def reserve(i):
   x=self.ledger()
   try:x.reserve(str(i),hashlib.sha256(str(i).encode()).hexdigest(),.6);return True
   except ValueError:return False
   finally:x.close()
  with ThreadPoolExecutor(max_workers=2) as e: results=list(e.map(reserve,[1,2]))
  self.assertEqual(sum(results),1)
 def test_compiler_and_loop(self):
  p=json.loads((S/'assets/shot-plan.example.json').read_text());out=compile_plan(p)
  self.assertTrue(out['shots'][0]['requires_adapter_verification'])
  p['shots'][0]['loop']=True
  with self.assertRaises(ValueError):compile_plan(p)
 def test_static_translation(self):
  p=json.loads((S/'assets/shot-plan.example.json').read_text());p['shots'][0]['camera']['movement']='static'
  with self.assertRaises(ValueError):compile_plan(p)
 def media(self):
  p=self.root/'clip.mp4'
  subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=160x90:rate=30','-t','1','-c:v','libx264','-pix_fmt','yuv420p',str(p)],check=True,timeout=30)
  return p
 def fixture(self):
  p=self.media();h=hashlib.sha256(p.read_bytes()).hexdigest()
  c={'duration_seconds':1,'width':160,'height':90,'fps':30,'audio':'silent','min_motion_ratio':.7}
  d={'output':'clip.mp4','timeline':[{'start':0,'end':1,'asset':'clip.mp4','sha256':h,'motion_kind':'scene_motion','inspection':'passed','reviewer':'synthetic-fixture','evidence':'Offline moving test pattern, no cinematic quality assertion'}]}
  return c,d
 def test_valid_synthetic_media(self):
  c,d=self.fixture();self.assertTrue(validate(c,d,self.root)['valid'])
 def test_duration_motion_failure(self):
  c,d=self.fixture();shot=d['timeline'][0];d['timeline']=[dict(shot,start=0,end=.02),dict(shot,start=.02,end=1,motion_kind='still')]
  r=validate(c,d,self.root);self.assertFalse(r['valid']);self.assertAlmostEqual(r['motion_ratio'],.02)
 def test_wrapped_still_and_missing_review(self):
  c,d=self.fixture();d['timeline'][0]['motion_kind']='still';self.assertFalse(validate(c,d,self.root)['valid'])
  d['timeline'][0]['motion_kind']='scene_motion';d['timeline'][0]['evidence']='';self.assertFalse(validate(c,d,self.root)['valid'])
 def test_hash_audio_and_gaps(self):
  c,d=self.fixture();d['timeline'][0]['sha256']='bad';d['timeline'][0]['start']=.1;c['audio']='required'
  self.assertGreaterEqual(len(validate(c,d,self.root)['errors']),3)
 def test_nan_and_escape(self):
  c,d=self.fixture();c['duration_seconds']=float('nan')
  with self.assertRaises(ValueError):validate(c,d,self.root)
  c['duration_seconds']=1;d['output']='../escape.mp4'
  with self.assertRaises(ValueError):validate(c,d,self.root)

 def test_v2_cinematic_intelligence_blocks(self):
   p=json.loads((S/'assets/shot-plan.example.json').read_text());shot=compile_plan(p)['shots'][0]
   ci=shot['cinematic_intelligence']
   for key in ('frame_contract','optical_physics','movement_choreography','lighting_and_finishing','continuity_manifest','editing_plan','model_routing','visual_quality_gate','learning_record'):
    self.assertIn(key,ci)
   self.assertEqual(ci['optical_physics']['focal_length_mm'],50)
   self.assertIn(ci['visual_quality_gate']['risk_tier'],('standard','high','critical'))
   self.assertFalse(ci['model_routing']['verified_provider'])

 def test_v2_complexity_and_premium_vetoes(self):
   p=json.loads((S/'assets/shot-plan.example.json').read_text())
   s=p['shots'][0];s['camera']['movement']='orbit';s['movement_choreography']['focus_events']=['rack from foreground to eyes'];s['movement_choreography']['environmental_motion']=['curtain sweep','dust'];s['continuity']['props_geometry']=['critical product geometry and logo']
   ci=compile_plan(p)['shots'][0]['cinematic_intelligence']
   self.assertGreaterEqual(ci['movement_choreography']['complexity_level'],4)
   self.assertIn('face/identity break',ci['visual_quality_gate']['vetoes'])
   self.assertIn('critical product geometry break',ci['visual_quality_gate']['vetoes'])

if __name__=='__main__':unittest.main(verbosity=2)
