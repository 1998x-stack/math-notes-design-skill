import json, math, sys, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from parameterized_figures import render, validate, SPECS
from build import build
NS={'s':'http://www.w3.org/2000/svg'}
CASES=json.loads((ROOT/'evals/parameterized-cases.json').read_text(encoding='utf-8'))


class ParameterizedFigures(unittest.TestCase):
    def test_all_families_and_build(self):
        self.assertEqual(set(SPECS),{v['kind'] for v in CASES})
        for spec in CASES:
            for language in ('zh-CN','en','en-GB'):
                with self.subTest(spec=spec,language=language):
                    svg=render(spec,'fig1',language)
                    self.assertEqual(svg,render(spec,'fig1',language))
                    root=ET.fromstring(svg)
                    self.assertTrue(root.get('aria-label'))
                    if language!='zh-CN':
                        self.assertNotRegex(svg,r'[\u3400-\u9fff]')
                    d={'title':'Diagram','series':'Math','stage':'high-school','language':language,'platform':'xiaohongshu','mode':'editorial','cards':[{'layout':'visual','title':'Diagram','figure_spec':spec,'caption':'Example'}]}
                    self.assertIn(svg,build(d))

    def test_invalid(self):
        for spec in [
            {'kind':'clock','hour':24,'minute':0},
            {'kind':'clock','hour':True,'minute':0},
            {'kind':'clock','hour':1,'minute':0,'svg':'<script/>'},
            {'kind':'fraction-circle','numerator':4,'denominator':3},
            {'kind':'ruler','start':15,'length':10},
            {'kind':'reciprocal-function','k':0},
            {'kind':'logarithmic-function','base':1},
            {'kind':'linear-function','m':float('nan'),'b':0},
            {'kind':'ellipse','a':2,'b':3},
            {'kind':'normal-interval','mu':0,'sigma':1,'z_low':2,'z_high':1},
            {'kind':'integral-area','a':2,'b':2},
            {'kind':'space-vector','x':0,'y':0,'z':0},
            {'kind':'probability-tree','p':1.1,'q_given_a':0,'q_given_not_a':0},
        ]:
            with self.subTest(spec=spec):
                with self.assertRaises(ValueError): validate(spec)
        d={'title':'Diagram','series':'Math','cards':[{'layout':'visual','title':'Diagram','figure':'projection','figure_spec':CASES[0]}]}
        with self.assertRaises(ValueError):build(d)

    def test_geometry_and_probability(self):
        root=ET.fromstring(render({'kind':'clock','hour':10,'minute':37},'test'))
        hands={e.get('data-hand'):float(e.get('data-angle')) for e in root.findall('.//s:line',NS) if e.get('data-hand')}
        self.assertEqual(hands,{'hour':318.5,'minute':222.0})
        svg=render({'kind':'fraction-circle','numerator':3,'denominator':8},'test')
        self.assertEqual(svg.count('fill="var(--accent)" stroke="var(--ink)"'),3)
        self.assertEqual(svg.count('fill="var(--surface)" stroke="var(--ink)"'),5)
        self.assertIn('0.6827',render({'kind':'normal-interval','mu':10,'sigma':2,'z_low':-1,'z_high':1},'test'))
        self.assertIn('0.28',render({'kind':'probability-tree','p':.4,'q_given_a':.7,'q_given_not_a':.2},'test'))
        self.assertIn('A = 3',render({'kind':'integral-area','a':-1,'b':2},'test'))


if __name__=='__main__':
    unittest.main()
