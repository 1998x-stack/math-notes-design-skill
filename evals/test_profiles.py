import copy,json,sys,re,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build
from profiles import resolve,PROFILES
from figures import FIGURES,render_figure
from communication import review

def load(n):return json.loads((ROOT/'examples'/f'{n}.json').read_text())
class ProfileTests(unittest.TestCase):
 def setUp(self):self.d=load('student-feed')
 def test_default(self):
  for k in PROFILES['defaults']:self.d.pop(k,None)
  h=build(self.d);self.assertEqual(h.count('ID: 575281238'),len(self.d['cards']));self.assertNotIn('emptyandbetter',h)
 def test_douyin(self):
  self.d['platform']='douyin';h=build(self.d);self.assertEqual(h.count('@emptyandbetter'),len(self.d['cards']));self.assertNotIn('575281238',h)
 def test_wechat(self):
  self.d['platform']='wechat';h=build(self.d);self.assertEqual(h.count('ID: emptyandbetter'),len(self.d['cards']));self.assertEqual(h.count('class="brand-platform">微信</span>'),len(self.d['cards']));self.assertNotIn('@emptyandbetter',h);self.assertNotIn('575281238',h)
 def test_platform_locale_matrix(self):
  for lang in ('zh-CN','en','en-GB'):
   for key,brand in PROFILES['platforms'].items():
    d=load('student-feed' if lang=='zh-CN' else 'a-level-differentiation-en');d.update(platform=key,language=lang);h=build(d);label=brand['label_zh' if lang=='zh-CN' else 'label_en'];n=len(d['cards']);self.assertEqual(h.count(f'class="brand-platform">{label}</span>'),n);self.assertEqual(h.count(f'class="brand-id" dir="ltr">{brand["id_prefix"]}{brand["id"]}</span>'),n);self.assertEqual(h.count(f'class="brand-name" lang="zh-CN">{brand["name"]}</span>'),n)
 def test_exact_brand(self):
  self.d['footer']='custom';h=build(self.d);self.assertIn('title="custom"',h);self.assertIn('初高中数学</span>',h)
 def test_invalid_routes(self):
  for k in PROFILES['defaults']:
   d=copy.deepcopy(self.d);d[k]='unknown';self.assertRaises(ValueError,build,d)
 def test_stage_theme(self):
  for stage,p in PROFILES['stages'].items():
   d=load('dot-product');d['stage']=stage;d.pop('theme',None)
   for c in d['cards']:c.pop('theme',None)
   self.assertIn(f'data-theme="{p["theme"]}"',build(d))
 def test_english(self):
  d=load('a-level-differentiation-en');h=build(d);self.assertIn('lang="en-GB"',h);self.assertIn('Tangent: 2',h);self.assertIn('初高中数学',h);self.assertNotIn('切线斜率',h)
 def test_english_reject_untranslated(self):
  d=load('a-level-differentiation-en');d['cards'][1]['lead']='未翻译';self.assertRaisesRegex(ValueError,'untranslated Chinese prose',build,d)
 def test_english_mathml_text(self):
  d=load('a-level-differentiation-en');d['cards'][1]['formula']='<math><mtext>未翻译</mtext></math>';self.assertRaisesRegex(ValueError,'untranslated',build,d)
 def test_all_figures_bilingual(self):
  for name in FIGURES:
   for lang in ('en','en-GB'):
    s=render_figure(name,'test',lang);ET.fromstring(s);self.assertIsNone(re.search(r'[\u3400-\u9fff]',s))
 def test_exercise_short(self):
  d=load('middle-school-angles');self.assertEqual(review(d)['status'],'PASS');d['content_type']='notes';self.assertEqual(review(d)['status'],'FAIL')
 def test_exercise_needs_solution(self):
  d=load('middle-school-angles');d['cards'][1]['purpose']='explain';self.assertRaisesRegex(ValueError,'worked example',build,d)
 def test_primary_budget(self):
  d=load('primary-fractions');d['cards'][2]['blocks']*=3;self.assertRaisesRegex(ValueError,'competing blocks',build,d)
 def test_english_clickbait(self):
  d=load('a-level-differentiation-en');d['cards'][0]['lead']='Guaranteed grade A*';self.assertRaisesRegex(ValueError,'manipulative',build,d)
 def test_geometry(self):
  from fractions import Fraction
  self.assertEqual(Fraction(2,6),Fraction(1,3));self.assertEqual(180-2*50,80);self.assertEqual(3*2**2,12)
  self.assertEqual(render_figure('fraction-bar','f').count('<rect '),4)
 def test_schema_routes(self):
  s=json.loads((ROOT/'assets/content.schema.json').read_text())['properties'];self.assertEqual(set(s['platform']['enum']),set(PROFILES['platforms']));self.assertEqual(set(s['stage']['enum']),set(PROFILES['stages']));self.assertEqual(set(s['language']['enum']),set(PROFILES['languages']))
