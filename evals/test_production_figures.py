import json, math, sys, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from figures import FIGURES,render_figure
from build import build
NS={'s':'http://www.w3.org/2000/svg'}
class ProductionFigures(unittest.TestCase):
    def svg(self,name,language='en'):
        return ET.fromstring(render_figure(name,'test',language))
    def test_registry_schema_equal(self):
        schema=json.loads((ROOT/'assets/content.schema.json').read_text())
        self.assertEqual(set(FIGURES),set(schema['$defs']['card']['properties']['figure']['enum']))
    def test_clock_geometry(self):
        for h,m in ((3,0),(3,30),(8,15),(6,45),(12,0)):
            root=self.svg(f'clock-{h}-{m:02d}')
            hands={e.attrib['data-hand']:e for e in root.findall('.//s:line',NS) if 'data-hand' in e.attrib}
            self.assertEqual(set(hands),{'hour','minute'})
            for name,angle,length in (('hour',(h%12)*30+m/2,88),('minute',m*6,128)):
                a=hands[name].attrib
                self.assertAlmostEqual(float(a['x2']),380+length*math.sin(math.radians(angle)),places=2)
                self.assertAlmostEqual(float(a['y2']),220-length*math.cos(math.radians(angle)),places=2)
            self.assertEqual(len(root.findall('.//s:text',NS)),12)
    def test_stick_counts(self):
        for v in (23,45,100):
            root=self.svg(f'sticks-{v}')
            groups=[e for e in root.findall('.//s:g',NS) if e.get('data-bundle')=='ten']
            self.assertEqual(len(groups),v//10)
            for g in groups:self.assertEqual(len(g.findall('s:line',NS)),10)
            self.assertEqual(sum(e.get('data-stick')=='one' for e in root.findall('.//s:line',NS)),v%10)
    def test_place_value(self):
        for v in (23,32,45,100):
            root=self.svg(f'place-value-{v}')
            groups=[g for g in root.findall('.//s:g',NS) if 'data-place' in g.attrib]
            self.assertEqual(len(groups),3)
            self.assertEqual(sum(int(g.get('data-place'))*len(g.findall('s:circle',NS)) for g in groups),v)
            for g in groups:self.assertEqual(int(g.get('data-digit')),len(g.findall('s:circle',NS)))
    def test_advanced_and_bilingual_build(self):
        for name in ["clock-3-00","clock-3-30","clock-8-15","clock-6-45","clock-12-00","sticks-23","sticks-45","sticks-100","place-value-23","place-value-32","place-value-45","place-value-100","unit-circle-30","interval-closed-open","normal-symmetric"]:
            for language in ('zh-CN','en'):
                svg=render_figure(name,'test',language)
                ET.fromstring(svg)
                d={'title':'Diagram','series':'Math','stage':'primary','language':language,'platform':'xiaohongshu','content_type':'notes','mode':'editorial','theme':'matcha','cards':[{'layout':'visual','title':'Diagram','figure':name}]}
                self.assertIn('<svg',build(d))
        circle=self.svg('unit-circle-30')
        point=next(e for e in circle.findall('.//s:circle',NS) if e.get('class')=='point')
        self.assertAlmostEqual((float(point.get('cx'))-360)/155,math.sqrt(3)/2,places=4)
        self.assertAlmostEqual((220-float(point.get('cy')))/155,.5,places=4)
        interval=self.svg('interval-closed-open')
        ends=interval.findall('.//s:circle',NS)
        self.assertEqual([e.get('fill') for e in ends],['var(--accent)','var(--paper)'])
        self.assertIn('symmetric',self.svg('normal-symmetric').get('aria-label'))
