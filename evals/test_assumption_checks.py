import sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from symbolic_checks import _worker,verify,verified_mathml
R={'kind':'real','exclude':[]}
def claim(l,r,variables=('a','b'),kind='identity',assumptions=None,**kw):
    c=dict(kind=kind,variables=list(variables),domain=R,lhs=l,rhs=r,**kw)
    if assumptions:c['assumptions']=assumptions
    return c
def rel(kind,l,r=0):return dict(kind=kind,lhs=l,rhs=r)
class AssumptionTests(unittest.TestCase):
    def status(self,c,expected):
        v=_worker(c);self.assertEqual(v['status'],expected,v)
    def test_rational_guards(self):
        l=['div',['mul','a','b'],'b']
        self.status(claim(l,'a',assumptions=[rel('ne','b')]),'PROVED')
        self.status(claim(l,'a'),'DISPROVED')
        self.status(claim(['div','a',['mul','a','b']],['div',1,'b'],assumptions=[rel('ne','a'),rel('ne','b')]),'PROVED')
    def test_sign_and_integer(self):
        self.status(claim(['sqrt',['pow','a',2]],'a',('a',),assumptions=[rel('ge','a')]),'PROVED')
        self.status(claim(['sin',['mul','pi','n']],0,('n',),assumptions=[{'kind':'integer','variable':'n'}]),'PROVED')
        self.status(claim('a','a',('a',),assumptions=[rel('gt','a'),rel('lt','a')]),'UNKNOWN')
    def test_inequality(self):
        self.status(claim(['pow',['sub','a','b'],2],0,kind='inequality',relation='ge'),'PROVED')
        self.status(claim(['div',['add','a','b'],2],['sqrt',['mul','a','b']],kind='inequality',relation='ge',assumptions=[rel('ge','a'),rel('ge','b')]),'PROVED')
        self.status(claim('a','b',kind='inequality',relation='gt'),'DISPROVED')
    def test_trig(self):
        self.status(claim(['sin',['add','a','b']],['add',['mul',['sin','a'],['cos','b']],['mul',['cos','a'],['sin','b']]]),'PROVED')
        self.status(claim(['tan','a'],['div',['sin','a'],['cos','a']],('a',),assumptions=[rel('ne',['cos','a'])]),'PROVED')
    def test_counterexample(self):
        c=claim(['pow','a',2],'a',('a',),kind='counterexample',relation='eq',witness={'a':2})
        self.assertEqual(verify(c)['status'],'PROVED')
        self.assertIn('≠',ET.fromstring(verified_mathml(c)).itertext())
        c['witness']={'a':1};self.status(c,'DISPROVED')
        c['assumptions']=[rel('gt','a')];c['witness']={'a':-2};self.status(c,'DISPROVED')
        c['lhs']=['div','a',0];c['witness']={'a':2};self.status(c,'DISPROVED')

    def test_schema_and_build(self):
        import json
        from jsonschema import Draft202012Validator
        from build import build
        schema=json.loads((ROOT/'assets/content.schema.json').read_text())
        c=claim(['div',['mul','a','b'],'b'],'a',assumptions=[rel('ne','b')])
        deck={'title':'Cancellation','series':'Algebra','cards':[{'layout':'visual','title':'Cancellation','symbolic_claim':c}]}
        Draft202012Validator(schema).validate(deck)
        self.assertIn('≠',build(deck))
        c=claim(['pow',['sub','a','b'],2],0,kind='inequality',relation='ge')
        deck['cards'][0]['symbolic_claim']=c
        Draft202012Validator(schema).validate(deck)
        self.assertIn('≥',build(deck))
