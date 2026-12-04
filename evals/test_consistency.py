import copy,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from check_sync import manifest,differences
from check_variants import check

class ConsistencyTests(unittest.TestCase):
    def test_sync(self):
        with tempfile.TemporaryDirectory() as temp:
            a=Path(temp)/'a';b=Path(temp)/'b'
            for p in (a,b):
                p.mkdir();(p/'SKILL.md').write_text('skill')
            self.assertEqual(differences(manifest(a),manifest(b)),[])
            (b/'README.md').write_text('drift')
            self.assertEqual(differences(manifest(a),manifest(b)),['README.md'])
    def test_six_variants(self):
        base={'title':'Math','series':'Math','stage':'primary','cards':[{'layout':'visual','title':'Math','figure_spec':{'kind':'clock','hour':3,'minute':15}}]}
        decks=[dict(copy.deepcopy(base),language=l,platform=p) for l in ('zh-CN','en') for p in ('xiaohongshu','douyin','wechat')]
        self.assertEqual(check(decks)['status'],'PASS')
        decks[-1]['cards'][0]['figure_spec']['minute']=16
        with self.assertRaises(ValueError):check(decks)

    def test_content_and_math_drift(self):
        base={'title':'Math','series':'Math','stage':'primary','cards':[{'layout':'visual','title':'Math','formula':'<math><mn>2</mn><mo>+</mo><mn>3</mn></math>'}]}
        decks=[dict(copy.deepcopy(base),language=l,platform=p) for l in ('zh-CN','en') for p in ('xiaohongshu','douyin','wechat')]
        self.assertEqual(check(decks)['status'],'PASS')
        decks[-1]['cards'][0]['title']='Different'
        with self.assertRaises(ValueError):check(decks)
        decks[-1]['cards'][0]['title']='Math'
        for d in decks[3:]:d['cards'][0]['formula']='<math><mn>2</mn><mo>+</mo><mn>4</mn></math>'
        with self.assertRaises(ValueError):check(decks)
