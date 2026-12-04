import sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from sync_skill import sync
from check_sync import manifest,differences

class MirrorTests(unittest.TestCase):
    def test_mirror_copy_delete_and_exclusion(self):
        with tempfile.TemporaryDirectory() as t:
            a,b=Path(t)/'a',Path(t)/'b'
            for p in (a,b):
                p.mkdir();(p/'SKILL.md').write_text('skill')
                (p/'.github').mkdir();(p/'.github'/'ci').write_text(p.name)
            (a/'new').write_text('source');(b/'old').write_text('obsolete')
            self.assertEqual(sync(a,b),2)
            self.assertEqual(differences(manifest(a),manifest(b)),[])
            self.assertEqual((b/'.github'/'ci').read_text(),'b')
            self.assertEqual(sync(a,b),0)
            with self.assertRaises(ValueError):sync(a,a)
