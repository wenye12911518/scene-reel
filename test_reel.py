import json,unittest
from pathlib import Path
from reel import plan,stamp
class Reel(unittest.TestCase):
    def setUp(self):
        self.s=json.loads(Path('demo.json').read_text(encoding='utf8'))
    def test_default(self):self.assertEqual(plan(self.s),[48]*3)
    def test_manifest(self):self.assertEqual(plan(self.s,{'shots':[{'duration':1.5}]*3}),[36]*3)
    def test_mismatch(self):
        with self.assertRaises(ValueError):plan(self.s,{'shots':[]})
    def test_timestamp(self):
        self.assertEqual(stamp(1441),'00:01:00,042')
    def test_bounds(self):
        for k,v in [('seconds',0),('percent',101),('caption',''),('title','a'*121)]:
            self.setUp()
            self.s['scenes'][0][k]=v
            with self.assertRaises(ValueError):plan(self.s)

    def test_subtitle_markup(self):
        self.s['scenes'][0]['caption']='<b>demo</b>'
        with self.assertRaises(ValueError): plan(self.s)
