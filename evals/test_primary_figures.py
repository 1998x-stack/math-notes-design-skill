import re, sys, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from figures import FIGURES, render_figure
from build import build

NEW=['object-pairing-3-2','object-pairing-2-5','number-bond-5','number-bond-6','number-bond-7','number-bond-6-question','number-bond-7-question']
LEGACY=['projection','negative-projection','quadratic','restricted-quadratic','derivative','fraction-bar','triangle-angles','triangle-question']

def local(e):return e.tag.split('}')[-1]
def root(s):return ET.fromstring(s)
def elements(s,name):return [e for e in root(s).iter() if local(e)==name]
def texts(s):return [''.join(e.itertext()) for e in elements(s,'text')]
def objects(s,kind):return [e for e in elements(s,'g') if e.get('data-object')==kind]
def groups(s,value):return [e for e in elements(s,'g') if e.get('data-group')==value]
def sticks(g):return [e for e in g.iter() if local(e)=='rect' and e.get('class')=='stick']
def connectors(s):return [(e.get('data-pair'),e.get('d')) for e in elements(s,'path') if e.get('data-pair')]
def endpoints(d):
    m=re.fullmatch(r'M([0-9.]+) ([0-9.]+) V([0-9.]+)',d)
    if not m:raise AssertionError(f'not a vertical one-to-one connector: {d}')
    return tuple(map(float,m.groups()))

class PrimaryFigureTests(unittest.TestCase):
    def check_pairing(self,name,left_kind,right_kind,left_count,right_count,matched,left_label,right_label,unmatched_label):
        zh=render_figure(name,'test')
        left=objects(zh,left_kind);right=objects(zh,right_kind)
        self.assertEqual((len(left),len(right)),(left_count,right_count))
        left_shape={'apple':'circle','square':'rect'}[left_kind];right_shape={'pear':'path','circle':'circle'}[right_kind]
        for g in left:self.assertEqual(sum(local(c)==left_shape for c in g),1)
        for g in right:self.assertTrue(any(local(c)==right_shape for c in g))
        pairs=connectors(zh);self.assertEqual(len(pairs),matched)
        xs=[];ys=[]
        for label,d in pairs:
            x,y1,y2=endpoints(d);xs.append(x);ys.append((y1,y2))
            self.assertLess(y1,y2)
        self.assertEqual(len(xs),len(set(xs)))
        left_centers={float(g.get('data-cx')) for g in left};right_centers={float(g.get('data-cx')) for g in right}
        self.assertTrue(set(xs)<=left_centers);self.assertTrue(set(xs)<=right_centers)
        # Each connector joins a distinct left and distinct right object; unmatched objects have no connector.
        self.assertEqual(len(left_centers-set(xs)),left_count-matched)
        self.assertEqual(len(right_centers-set(xs)),right_count-matched)
        visible=' | '.join(texts(zh))
        for label in (left_label,right_label,unmatched_label):self.assertIn(label,visible)
        return zh,left,right,xs,ys

    def test_object_pairing_3_2(self):
        zh,left,right,xs,ys=self.check_pairing('object-pairing-3-2','apple','pear',3,2,2,'苹果 3 个','梨 2 个','未配对')
        self.assertEqual([float(g.get('data-cx')) for g in left],[250,435,620])
        self.assertEqual([float(g.get('data-cx')) for g in right],[250,435])
        self.assertEqual(xs,[250,435]);self.assertNotIn(620,xs)
        self.assertEqual(ys,[(133,243),(133,243)])

    def test_object_pairing_2_5(self):
        zh,left,right,xs,ys=self.check_pairing('object-pairing-2-5','square','circle',2,5,2,'正方形 2 个','圆形 5 个','未配对 3 个')
        self.assertEqual([float(g.get('data-cx')) for g in left],[250,362.5])
        self.assertEqual([float(g.get('data-cx')) for g in right],[250,362.5,475,587.5,700])
        self.assertEqual(xs,[250,362.5]);self.assertEqual([x for x in [475,587.5,700] if x not in xs],[475,587.5,700])
        self.assertEqual(ys,[(131,249),(131,249)])

    def check_bond(self,name,whole,parts):
        s=render_figure(name,'test')
        whole_groups=groups(s,'whole');part_groups=groups(s,'part')
        self.assertEqual(len(whole_groups),1);self.assertEqual(len(part_groups),2)
        whole_sticks=sticks(whole_groups[0]);counts=[len(sticks(g)) for g in part_groups]
        self.assertEqual(len(whole_sticks),whole);self.assertEqual(counts,parts)
        self.assertEqual(sum(counts),len(whole_sticks))
        self.assertEqual([g.get('data-part') for g in part_groups],['left','right'])
        self.assertEqual([g.get('data-label') for g in part_groups],[str(x) for x in parts])
        all_sticks=[e for e in elements(s,'rect') if e.get('class')=='stick']
        self.assertEqual(len(all_sticks),len(whole_sticks)+sum(counts))
        visible=' | '.join(texts(s))
        self.assertIn(f'整体 {whole}',visible)
        for part in parts:self.assertIn(f'部分 {part}',visible)
        return s,whole_groups,part_groups

    def test_number_bond_5(self):
        self.check_bond('number-bond-5',5,[2,3])

    def test_number_bond_6_and_7(self):
        self.check_bond('number-bond-6',6,[2,4])
        self.check_bond('number-bond-7',7,[3,4])

    def test_question_variants_hide_numeric_answer(self):
        for name,whole,known,hidden in [('number-bond-6-question',6,2,4),('number-bond-7-question',7,3,4)]:
            for lang in ('zh-CN','en','en-GB'):
                s=render_figure(name,'test',lang);r=root(s)
                whole_g=groups(s,'whole');part_g=groups(s,'part')
                self.assertEqual(len(sticks(whole_g[0])),whole)
                self.assertEqual([g.get('data-label') for g in part_g],[str(known),'?'])
                self.assertEqual(len(sticks(part_g[0])),known)
                self.assertEqual(len(sticks(part_g[1])),hidden)
                visible=texts(s);aria=r.get('aria-label')
                self.assertIn('?',' '.join(visible))
                self.assertNotIn('4',' '.join(visible+[aria]))

    def test_labels_inside_viewbox(self):
        for name in NEW:
            for lang in ('zh-CN','en'):
                r=root(render_figure(name,'test',lang));vb=[float(x) for x in r.get('viewBox').split()]
                x0,y0,width,height=vb
                for t in r.iter():
                    if local(t)!='text':continue
                    x=float(t.get('x'))
                    y=float(t.get('y'))
                    self.assertGreaterEqual(x,x0);self.assertLessEqual(x,x0+width)
                    self.assertGreaterEqual(y,y0+4);self.assertLessEqual(y,y0+height-4)

    def test_bilingual_labels(self):
        expect={
            'object-pairing-3-2':['Apples: 3','Pears: 2','Unmatched'],
            'object-pairing-2-5':['Squares: 2','Circles: 5','3 unmatched'],
            'number-bond-5':['Whole 5','Part 2','Part 3'],
            'number-bond-6':['Whole 6','Part 2','Part 4'],
            'number-bond-7':['Whole 7','Part 3','Part 4'],
            'number-bond-6-question':['Whole 6','Part 2','Part ?'],
            'number-bond-7-question':['Whole 7','Part 3','Part ?']
        }
        for name,labels in expect.items():
            for lang in ('en','en-GB'):
                s=render_figure(name,'test',lang)
                self.assertIsNone(re.search(r'[\u3400-\u9fff]',s))
                for label in labels:self.assertIn(label,s)
            if name.startswith('number-bond'):
                self.assertIn('整体',render_figure(name,'test'))
                self.assertIn('部分',render_figure(name,'test'))

    def test_legacy_figure_geometry_intact(self):
        self.assertTrue(set(LEGACY).issubset(FIGURES))
        self.assertIn('M160 330 L520 90',FIGURES['projection']('test'))
        self.assertIn('M395 310 L110 120',FIGURES['negative-projection']('test'))
        self.assertIn('cx="484" cy="326"',FIGURES['restricted-quadratic']('test'))
        self.assertIn('cx="375" cy="325"',FIGURES['derivative']('test'))
        self.assertEqual(FIGURES['fraction-bar']('test').count('<rect '),4)
        self.assertIn('80°',FIGURES['triangle-angles']('test'))
        self.assertIn('>?</text>',FIGURES['triangle-question']('test'))

    def test_build_accepts_new_presets(self):
        needles={'object-pairing-3-2':'苹果 3 个','object-pairing-2-5':'正方形 2 个','number-bond-5':'整体 5',
                 'number-bond-6':'整体 6','number-bond-7':'整体 7','number-bond-6-question':'部分 ?','number-bond-7-question':'部分 ?'}
        for name,needle in needles.items():
            d={'title':'Fixture','series':'Fixture','stage':'primary','language':'zh-CN','platform':'xiaohongshu',
               'cards':[{'layout':'concept','title':'Fixture','figure':name,'caption':'Fixture caption'}]}
            h=build(d)
            self.assertIn(needle,h)
            self.assertIn('<figure class="figure">',h)

if __name__=='__main__':unittest.main()
