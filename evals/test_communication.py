import copy,json,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build
from communication import review
from figures import FIGURES

def load(name):return json.loads((ROOT/'examples'/f'{name}.json').read_text())
class CommunicationTests(unittest.TestCase):
    def setUp(self):self.d=load('student-feed')
    def rejects(self,needle):
        r=review(self.d);self.assertEqual(r['status'],'FAIL');self.assertTrue(any(needle in e for e in r['errors']),r);self.assertRaises(ValueError,build,self.d)
    def test_all_modes(self):
        for name in ['student-feed','parent-feed','classroom']:
            d=load(name);self.assertEqual(review(d)['status'],'PASS');self.assertIn(f'data-mode="{name}"',build(d))
    def test_page_limit_matches_schema(self):
        d=copy.deepcopy(self.d)
        explain=copy.deepcopy(d['cards'][1])
        explain.pop('question_id',None);explain.pop('answer_to',None);explain['purpose']='explain'
        while len(d['cards'])<30:d['cards'].insert(1,copy.deepcopy(explain))
        result=review(d)
        self.assertEqual(result['status'],'PASS',result)
        self.assertTrue(any('more than 9' in w for w in result['warnings']))
        d['cards'].insert(1,copy.deepcopy(explain))
        self.assertEqual(review(d)['status'],'FAIL')
    def test_legacy(self):self.assertEqual(review(load('dot-product'))['status'],'SKIP')
    def test_goal(self):self.d.pop('goal');self.rejects('observable goal')
    def test_clickbait(self):self.d['cards'][0]['lead']='保证提分';self.rejects('manipulative')
    def test_inducement(self):self.d['cards'][0]['takeaway']='点赞自取';self.rejects('manipulative')
    def test_title_budget(self):self.d['cards'][0]['title']='这是一个远远超过了缩略图可读预算的数学笔记标题';self.rejects('headline')
    def test_text_budget(self):self.d['cards'][2]['lead']='数学知识'*40;self.rejects('weighted text')
    def test_focus(self):self.d['cards'][0]['formula']='<math><mn>1</mn></math>';self.rejects('competing mathematical')
    def test_theme_consistency(self):self.d['cards'][1]['theme']='morandi';self.rejects('single theme')
    def test_too_many_blocks(self):self.d['cards'][0]['blocks']=[{'title':'A','text':'a'},{'title':'B','text':'b'}];self.rejects('competing blocks')
    def test_missing_cover_promise(self):self.d['cards'][0].pop('lead');self.rejects('concrete promise')
    def test_missing_cue(self):self.d['cards'][1].pop('cue');self.rejects('labelled takeaway')
    def test_unanswered(self):self.d['cards'].pop();self.rejects('without answer')
    def test_delayed_answer(self):c=copy.deepcopy(self.d['cards'][1]);self.d['cards'].insert(-1,c);self.rejects('immediately follow')
    def test_wrong_link(self):self.d['cards'][-1]['answer_to']='wrong';self.rejects('previous unanswered')
    def test_parent_no_action(self):self.d=load('parent-feed');self.d['cards'][2]['purpose']='explain';self.rejects('concrete supportive action')
    def test_no_example(self):self.d['cards'][2]['purpose']='explain';self.rejects('worked example')
    def test_negative_projection(self):
        self.assertEqual(-3*4+2*0,-12);self.assertEqual(-12/4,-3)
        root=ET.fromstring(FIGURES['negative-projection']('test'));self.assertIn('−3',root.attrib['aria-label']);self.assertIn('M395 310 L110 120',FIGURES['negative-projection']('test'))
    def test_restricted_quadratic(self):
        self.assertEqual(min(((x-2)**2+1,x) for x in (3,5)),(2,3));self.assertEqual((5-2)**2+1,10)
        root=ET.fromstring(FIGURES['restricted-quadratic']('test'));self.assertIn('x=3',root.attrib['aria-label']);self.assertIn('cx="484" cy="326"',FIGURES['restricted-quadratic']('test'))
