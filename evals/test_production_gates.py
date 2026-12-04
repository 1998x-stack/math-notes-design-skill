import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from math_checks import check,verify,COUNTEREXAMPLES
from topic_router import recommend
from teaching import verify_storyboards,verify_template
from build import build

class ProductionGateTests(unittest.TestCase):
    def test_numeric_applicability(self):
        for rule,values in COUNTEREXAMPLES.items():
            self.assertEqual(check({'rule':rule,'values':values})['status'],'FAIL')
        self.assertEqual(check({'rule':'logarithm','values':{'argument':2,'base':.5}})['status'],'PASS')
        self.assertEqual(check({'rule':'quadratic-formula','values':{'a':1,'b':2,'c':1}})['status'],'PASS')
        with self.assertRaises(ValueError):verify([{'rule':'rational-cancellation','values':{'factor':0}}])
        d={'title':'Division','series':'Math','cards':[{'layout':'visual','title':'Division','math_checks':[{'rule':'division','values':{'denominator':0}}]}]}
        with self.assertRaises(ValueError):build(d)
    def test_topic_routes(self):
        self.assertEqual(recommend({'id':'T1','title':'二次函数','domain':'functions'})['model'],'quadratic-function')
        self.assertEqual(recommend({'id':'T2','title':'未知','domain':'plane_geometry'})['status'],'DOMAIN_HINT')
        self.assertEqual(recommend({'id':'T3','title':'集合','domain':'logic'})['status'],'TEXT_OR_MATHML')
    def test_storyboard(self):
        d=json.loads((ROOT/'examples/scene-construction.json').read_text())
        for c in d['cards']:c['storyboard']='triangle'
        verify_storyboards(d['cards']);build(d)
        d['cards'][1]['figure_scene']['bounds'][1]+=1
        with self.assertRaises(ValueError):verify_storyboards(d['cards'])
    def test_templates(self):
        d={'teaching_template':'foundation','cards':[{'purpose':p} for p in ('hook','explain','example','practice','answer')]}
        verify_template(d)
        d['cards'].pop()
        with self.assertRaises(ValueError):verify_template(d)
