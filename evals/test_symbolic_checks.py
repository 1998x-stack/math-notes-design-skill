import copy,json,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from symbolic_checks import verify,verified_mathml,_worker
from build import build
R={'kind':'real','exclude':[]}
def claim(lhs,rhs,kind='identity',domain=None,variables=None,**kw):
    return dict(kind=kind,variables=variables or ['x'],domain=domain or R,lhs=lhs,rhs=rhs,**kw)
class SymbolicTests(unittest.TestCase):
    def assertStatus(self,c,status):
        r=_worker(c);self.assertEqual(r['status'],status,r)
    def test_polynomial_and_trig(self):
        self.assertStatus(claim(['pow',['add','x',1],2],['add',['pow','x',2],['mul',2,'x'],1]),'PROVED')
        self.assertStatus(claim(['add',['pow',['sin','x'],2],['pow',['cos','x'],2]],1),'PROVED')
        self.assertStatus(claim(['pow',['add','x','y'],2],['add',['pow','x',2],['mul',2,'x','y'],['pow','y',2]],variables=['x','y']),'PROVED')
    def test_domain_preserved(self):
        self.assertStatus(claim(['div','x','x'],1),'DISPROVED')
        self.assertStatus(claim(['div','x','x'],1,domain={'kind':'real','exclude':[0]}),'PROVED')
        self.assertStatus(claim(['sqrt',['pow','x',2]],'x'),'DISPROVED')
        self.assertStatus(claim(['sqrt',['pow','x',2]],['abs','x']),'PROVED')
        self.assertStatus(claim(['mul',0,['div',1,'x']],0),'DISPROVED')
        self.assertStatus(claim(['sqrt',['pow','x',2]],'x',domain={'kind':'interval','lower':0,'upper':5,'left_open':False,'right_open':False,'exclude':[]}),'PROVED')
        self.assertStatus(claim(['log','x'],['div',1,'x'],'derivative'),'DISPROVED')
        self.assertStatus(claim(['abs','x'],1,'derivative'),'DISPROVED')
    def test_calculus_and_solutions(self):
        self.assertStatus(claim(['pow','x',3],['mul',3,['pow','x',2]],'derivative'),'PROVED')
        self.assertStatus(claim(['div',1,'x'],['log',['abs','x']],'antiderivative',{'kind':'real','exclude':[0]}),'PROVED')
        self.assertStatus(claim(['pow','x',2],['div',1,3],'definite-integral',{'kind':'interval','lower':0,'upper':1,'left_open':False,'right_open':False,'exclude':[]}),'PROVED')
        self.assertStatus(claim(['pow','x',2],4,'equation-solutions',solutions=[-2,2]),'PROVED')
        self.assertStatus(claim(['pow','x',2],4,'equation-solutions',solutions=[2]),'DISPROVED')
        self.assertStatus(claim(['div',['sub',['pow','x',2],1],['sub','x',1]],2,'equation-solutions',{'kind':'real','exclude':[1]},solutions=[]),'PROVED')
    def test_unknown_and_invalid(self):
        self.assertStatus(claim(['div','x','y'],['div','x','y'],variables=['x','y']),'DISPROVED')
        for c in [claim(['exec','x'],1),claim(['pow','x',999],1),claim(True,1),claim('__import__',1)]:
            self.assertEqual(verify(c)['status'],'INVALID')
    def test_generated_formula_build_and_fail_closed(self):
        c=claim(['add','x','x'],['mul',2,'x'])
        self.assertEqual(verify(c)['status'],'PROVED')
        self.assertEqual(ET.fromstring(verified_mathml(c)).tag,'math')
        d={'title':'Identity','series':'Math','language':'en','cards':[{'layout':'visual','title':'Identity','symbolic_claim':c}]}
        self.assertIn('<mtable>',build(d))
        d['cards'][0]['symbolic_claim']=claim(['div','x','x'],1)
        with self.assertRaises(ValueError):build(d)
        d['cards'][0]['symbolic_claim']=c;d['cards'][0]['purpose']='practice'
        with self.assertRaises(ValueError):build(d)
    def test_schema_alignment(self):
        import jsonschema
        schema=json.loads((ROOT/'assets/content.schema.json').read_text())
        d={'title':'Identity','series':'Math','cards':[{'layout':'visual','title':'Identity','symbolic_claim':claim(['add','x','x'],['mul',2,'x'])}]}
        jsonschema.Draft202012Validator(schema).validate(d)
