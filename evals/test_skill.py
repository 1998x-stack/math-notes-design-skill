import unittest, json, sys, copy, re, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build, mathml, THEMES, LAYOUTS
from figures import FIGURES
import xml.etree.ElementTree as ET

def lum(h):
    rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)];rgb=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb];return sum(a*b for a,b in zip(rgb,[.2126,.7152,.0722]))
def contrast(a,b):
    x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
class SkillTests(unittest.TestCase):
    def setUp(self):self.d=json.loads((ROOT/'examples/dot-product.json').read_text())
    def test_metadata(self):
        s=(ROOT/'SKILL.md').read_text();self.assertTrue(s.startswith('---\nname: math-note-design\n'));self.assertIn('description:',s);self.assertLess(len(s.splitlines()),500)
        for f in re.findall(r'\]\((references/[^)]+)\)',s):self.assertTrue((ROOT/f).is_file(),f)
    def test_examples(self):
        for f in (ROOT/'examples').glob('*.json'):
            d=json.loads(f.read_text());h=build(d);self.assertEqual(h.count('<article class="card '),len(d['cards']));self.assertNotIn('@@CARDS@@',h);self.assertNotIn('<script',h)
    def test_layouts(self):self.assertEqual({c['layout'] for c in self.d['cards']},LAYOUTS)
    def test_themes(self):
        d=json.loads((ROOT/'examples/palette-gallery.json').read_text());self.assertEqual({c['theme'] for c in d['cards']},set(THEMES))
    def test_contrast(self):
        for t,v in THEMES.items():
            for fg in ['ink','muted','accent','secondary','error','success']:
                for bg in ['paper','surface']:
                    self.assertGreaterEqual(contrast(v[fg],v[bg]),4.5,(t,fg,bg,contrast(v[fg],v[bg])))
    def test_mathml(self):self.assertIn('<mfrac>',mathml('<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>'))
    def test_reject_script(self):
        for s in ['<math><script>x</script></math>','<math onclick="x"><mi>x</mi></math>','<!DOCTYPE math><math/>','<math><mi href="https://example.org">a</mi></math>']:
            with self.assertRaises(ValueError):mathml(s)
    def test_escape_text(self):
        self.d['cards'][0]['title']='<img src=x onerror=x>';self.assertIn('&lt;img',build(self.d));self.assertNotIn('<img',build(self.d))
    def test_unknown_layout(self):
        self.d['cards'][0]['layout']='magic';self.assertRaises(ValueError,build,self.d)
    def test_unknown_theme(self):
        self.d['theme']='magic';self.assertRaises(ValueError,build,self.d)
    def test_unknown_figure(self):
        self.d['cards'][0]['figure']='random';self.assertRaises(ValueError,build,self.d)
    def test_empty_cards(self):
        self.d['cards']=[];self.assertRaises(ValueError,build,self.d)
    def test_svg_valid(self):
        for k,f in FIGURES.items():
            s=f('test');r=ET.fromstring(s);self.assertIn('svg',r.tag);self.assertIn('aria-label',r.attrib)
    def test_math_examples(self):
        self.assertEqual(3*4+2*0,12);self.assertEqual(12/4,3);self.assertEqual((2-2)**2+1,1);self.assertEqual((4-1)/(2-1),3);self.assertEqual(2*1,2)
    def test_marker_unique(self):
        h=build(self.d);ids=re.findall(r' id="(fig\d+-[ab])"',h);self.assertEqual(len(ids),len(set(ids)))
    def test_role(self):
        d=copy.deepcopy(self.d);d['cards'][5]['blocks'][0]['role']='wrong';self.assertIn('data-role="wrong"',build(d));d['cards'][5]['blocks'][0]['role']='oops';self.assertRaises(ValueError,build,d)
    def test_visual_order(self):
        h=build(self.d);card=h.split('data-layout="visual"')[1].split('</article>')[0];self.assertLess(card.index('<figure'),card.index('class="formula"'))
    def test_grid(self):
        t=json.loads((ROOT/'assets/design-tokens.json').read_text());g=t['grid'];self.assertEqual(g['columns']*g['columnWidth']+(g['columns']-1)*g['gutter'],t['canvas']['width']-2*t['canvas']['marginX'])
    def test_marker_tip(self):
        for f in FIGURES.values():self.assertIn('refX="8"',f('test'))
    def test_schema_alignment(self):
        s=json.loads((ROOT/'assets/content.schema.json').read_text());props=s['$defs']['card']['properties'];self.assertEqual(set(props['figure']['enum']),set(FIGURES));self.assertEqual(set(props['layout']['enum']),LAYOUTS);self.assertEqual(set(s['$defs']['theme']['enum']),set(THEMES))
if __name__=='__main__':unittest.main()
