import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from layout_planner import plan

class LayoutPlannerTests(unittest.TestCase):
    def test_plan_does_not_rewrite(self):
        d={'title':'Math','series':'Math','stage':'primary','mode':'classroom','cards':[{'layout':'visual','title':'Example','lead':'测'*170}]}
        before=repr(d);r=plan(d)
        self.assertEqual(r['pages'][0]['status'],'REVIEW_SPLIT')
        self.assertEqual(before,repr(d))
