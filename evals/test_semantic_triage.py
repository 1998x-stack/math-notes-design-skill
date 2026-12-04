import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from semantic_triage import classify_semantics
class SemanticTriageTests(unittest.TestCase):
    def test_never_infer_identity_from_equality(self):
        for text,kind in [('a+b=c','equation-definition-or-identity'),('定义：平均数','definition'),('方程 x=1','equation'),('若 a>b 则 a+c>b+c','theorem'),('恒等式 a+a=2a','identity'),('a²≥0','inequality'),('反例：x=2','counterexample')]:
            result=classify_semantics(text);self.assertEqual(result['candidate'],kind);self.assertTrue(result['review_required'])
