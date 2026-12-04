import copy,json,math,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from figure_scene import prepare,render,evaluate,derivative,section_points,cone_generators
from build import build
NS={'s':'http://www.w3.org/2000/svg'}
EXAMPLE=json.loads((ROOT/'examples/scene-construction.json').read_text(encoding='utf-8'))

def p(id,x,y):return {'kind':'point','id':id,'x':x,'y':y}
def obj(kind,id,**kw):return dict(kind=kind,id=id,**kw)
def scene(*objects,**kw):return dict(bounds=[-5,8,-5,8],objects=list(objects),**kw)

class SceneTests(unittest.TestCase):
    def test_storyboard_and_hidden_solution(self):
        s=EXAMPLE['cards'][1]['figure_scene']
        _,coords,visible=prepare(s)
        self.assertEqual(coords['H'],(2,0))
        self.assertTrue(visible['H'])
        root=ET.fromstring(render(s,'fig1','en',practice=True))
        self.assertNotIn('H',[x.text for x in root.findall('.//s:text',NS)])
        self.assertNotIn('2.000',root.get('aria-label'))
        self.assertIn('data-figure-kind="scene"',build(EXAMPLE))
        self.assertEqual(render(s,'fig1','en'),render(s,'fig1','en'))
    def test_geometry(self):
        s=scene(p('A',0,0),p('B',6,0),p('C',0,4),
          obj('midpoint','M',points=['A','B']),obj('bisector','D',points=['A','C','B']),
          obj('intersection','I',lines=[['A','B'],['C','M']]),obj('circle','O',center='A',radius=4),
          obj('polygon','T',points=['A','B','C']),obj('equal-mark','E',pairs=[['A','M'],['M','B']]),
          obj('angle','G',points=['A','C','B']),constraints=[{'kind':'on_circle','point':'C','circle':'O'}])
        _,q,_=prepare(s);self.assertEqual(q['M'],(3,0));self.assertEqual(q['I'],(3,0))
        self.assertAlmostEqual(q['D'][1],0)
        # M and I coincide by construction; suppress one duplicate label.
        s['objects'][5]['label']=False
        ET.fromstring(render(s,'fig2','en'))
    def test_curves_and_statistics(self):
        f=obj('function','F',family='quadratic',a=1,b=-2,c=0,domain=[-2,3])
        s=scene(f,obj('vertex','V',curve='F'),obj('curve-point','P',curve='F',x=2),
                obj('tangent','T',curve='F',x=2,domain=[0,3]),axes=True)
        _,q,_=prepare(s);self.assertEqual(q['V'],(1,-1));self.assertEqual(derivative(f,2),2)
        ET.fromstring(render(s,'f','en'))
        for o in [obj('scatter','S',points=[[0,1],[2,3]]),obj('histogram','H',edges=[0,1,3],counts=[2,4]),obj('boxplot','B',five=[0,1,2,3,4],y=1),
                  obj('cuboid','C',origin=[0,0,0],length=2,width=2,height=3),obj('pyramid','P',origin=[0,0,0],length=2,width=2,height=3),obj('cone','K',origin=[0,0,0],radius=2,height=3)]:
            ET.fromstring(render(scene(o),'f','zh-CN'))
    def test_reject_invalid(self):
        for s in [scene(p('A',0,0),p('A',1,2)),scene(p('A',0,0),obj('segment','S',points=['A','A'])),
                  scene(obj('function','F',family='reciprocal',a=1,b=0,c=0,domain=[-1,1])),
                  scene(p('A',0,0),p('B',2,0),p('C',2,2),obj('right-angle','R',points=['B','A','C'])),
                  scene(p('A',0,0),p('B',2,0),obj('segment','S',points=['A','B'],step=0),step=0)]:
            if s['objects'][-1]['id']=='S' and len(s['objects'])==3:s['objects'][1]['step']=1
            with self.assertRaises(ValueError):prepare(s)
        s=scene(p('A',0,0),p('B',2,0),obj('segment','S',points=['A','B']))
        s['objects'][1]['role']='solution'
        with self.assertRaises(ValueError):prepare(s,practice=True)
        s=scene(p('A',0,0));s['objects'][0]['label']='<svg>'
        with self.assertRaises(ValueError):prepare(s)
    def test_schema(self):
        try:import jsonschema
        except ImportError:self.skipTest('jsonschema optional')
        schema=json.loads((ROOT/'assets/content.schema.json').read_text())
        jsonschema.Draft202012Validator(schema).validate(EXAMPLE)

    def test_solids_sections_and_cumulative_frequency(self):
        for k in ('cuboid','triangular-prism','pyramid','cylinder','cone'):
            args={'radius':2,'height':3} if k in ('cylinder','cone') else {'length':3,'width':2,'height':3}
            o=obj(k,'S',origin=[0,0,0],**args)
            s=scene(o,obj('horizontal-section','H',solid='S',fraction=.5))
            ET.fromstring(render(s,'section','en'))
            self.assertTrue(all(math.isfinite(x) for p in section_points(o,.5) for x in p))
        o=obj('cone','S',origin=[0,0,0],radius=2,height=3)
        self.assertEqual(len(cone_generators(o)),2)
        s=scene(obj('cumulative-frequency','F',edges=[0,1,3],counts=[2,3]),axes=True)
        self.assertIn('Grouped cumulative frequency',render(s,'c','en'))
