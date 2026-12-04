import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from legacy_formula_audit import classify
from coverage_report import formula_inventory
class LegacyFormulaTests(unittest.TestCase):
    def test_exact_numeric(self):
        for t in ('0.1 + 0.2 = 0.3','3 × 4 = 12','2 < 3 ≤ 3','1/3 + 2/3 = 1','2^3=8','5−2=3'):
            self.assertEqual(classify(t)['status'],'EXACT_NUMERIC_PASS',t)
        self.assertEqual(classify('1+1=3')['status'],'EXACT_NUMERIC_FALSE_REVIEW')
        self.assertEqual(classify('1/0=0')['status'],'UNDEFINED_NUMERIC_REVIEW')
        self.assertEqual(classify('2/3 ÷ 3/4 = 8/9')['status'],'AMBIGUOUS_NOTATION_REVIEW')
        self.assertEqual(classify('12/18 = 12÷6/18÷6 = 2/3')['status'],'AMBIGUOUS_NOTATION_REVIEW')
        self.assertEqual(classify('(2/3) / (3/4) = 8/9')['status'],'EXACT_NUMERIC_PASS')
        self.assertEqual(classify('12/18 = (12÷6)/(18÷6) = 2/3')['status'],'EXACT_NUMERIC_PASS')
        self.assertEqual(classify('(2/3)÷(3/4)=8/9')['status'],'EXACT_NUMERIC_PASS')
        for t in ('a+b=c','1,2,3','2(x+1)=4','__import__("os")','3 cm = 3 cm','2^1000=3'):
            self.assertEqual(classify(t)['status'],'MANUAL_REQUIRED',t)
    def test_formula_inventory(self):
        rows,summary=formula_inventory([{'id':'T','domain':'arithmetic','stage':'primary','formulas':['1+1=2','a+b=c','1+1=3']}])
        self.assertEqual(len(rows),3);self.assertEqual(len(summary['review_flags']),1)

        self.assertEqual(summary['semantic_candidates']['equation-definition-or-identity'],3)
        self.assertTrue(all(r['semantic_triage']['review_required'] for r in rows))
