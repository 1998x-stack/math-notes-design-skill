import sys,unittest,tempfile,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from coverage_report import coverage,read_topics
class CoverageTests(unittest.TestCase):
    def test_inventory_separates_routes_and_files(self):
        topics=[{'id':'T1','title':'二次函数','stage':'junior','domain':'functions','formulas':['y=ax²']},
                {'id':'ALE-1','title':'集合','stage':'senior','kind':'a_level','domain':'logic','formulas':[]},
                {'id':'T3','title':'未知','stage':'primary','domain':'plane_geometry'}]
        paths=['notes/junior/T1/zh-CN/douyin/'+p for p in ('content.json','note.html','publication.json','review.md','png/manifest.json','png/card-01.png')]
        rows,s=coverage(topics,paths,'snapshot')
        self.assertEqual(s['topics'],3);self.assertEqual(s['expected_slots'],18)
        self.assertEqual(s['complete_file_slots'],1);self.assertEqual(s['formula_entries'],1)
        self.assertEqual(rows[0]['visual_fit'],'UNVERIFIED')
        self.assertEqual(rows[1]['stage'],'a-level')
        self.assertEqual(rows[2]['route_status'],'DOMAIN_HINT')
    def test_duplicate_canonical_ids_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.jsonl';row={'id':'T','title':'Test','domain':'logic'}
            p.write_text(json.dumps(row)+'\n'+json.dumps(row),encoding='utf-8')
            with self.assertRaises(ValueError):read_topics(d)
