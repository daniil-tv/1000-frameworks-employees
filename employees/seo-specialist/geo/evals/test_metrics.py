import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from geo_metrics import calculate

def row(i, status="ok", **kw):
    return dict(response_id=str(i), platform="example", mode="ui-search", cluster_id="c", status=status, mentions=[], recommendations=[], citations=[]) | kw

class MetricsTest(unittest.TestCase):
    def test_denominator(self):
        result = calculate([row(1, mentions=["a","a"], citations=["https://a.test/x","https://a.test/y"]), row(2), row(3,"error"), row(4,"no_answer")])[0]
        self.assertEqual(result["mentions"]["a"], {"count":1,"rate":0.5})
        self.assertEqual(result["domains"]["a.test"]["count"],1)
        self.assertEqual(result["valid"],2)
        self.assertAlmostEqual(result["availability"],2/3)
    def test_duplicates(self):
        with self.assertRaises(ValueError): calculate([row(1),row(1)])
    def test_invalid_recommendation(self):
        with self.assertRaises(ValueError): calculate([row(1,recommendations=["a"])])
    def test_separate_modes(self):
        self.assertEqual(len(calculate([row(1),row(2,mode="api")])),2)
    def test_empty(self):
        self.assertEqual(calculate([]),[])
    def test_error_labels(self):
        with self.assertRaises(ValueError): calculate([row(1,"error",mentions=["a"])])
    def test_bad_url(self):
        with self.assertRaises(ValueError): calculate([row(1,citations=["not a url"])])
if __name__ == "__main__":
    unittest.main()
