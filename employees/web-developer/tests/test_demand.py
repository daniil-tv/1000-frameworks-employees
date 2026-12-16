import tempfile
import unittest
from pathlib import Path
from scripts.demand import FIELDS, audit

ROW = "delivery,Wordstat,North,2026-01,count,12,buy,D,https://example.org/,include,fixture"


class Demand(unittest.TestCase):
    def probe(self, *rows):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            path.write_text(",".join(FIELDS) + "\n" + "\n".join(rows))
            return audit(path)["status"]

    def test_separate_sources(self):
        self.assertEqual(self.probe(ROW, ROW.replace("Wordstat", "Ads")), "PASS")

    def test_missing_volume(self):
        self.assertEqual(self.probe(ROW.replace(",12,", ",,")), "WARN")

    def test_zero(self):
        self.assertEqual(self.probe(ROW.replace(",12,", ",0,")), "PASS")

    def test_conflict(self):
        other = ROW.replace("Wordstat", "Ads").replace(".org/", ".org/other/")
        self.assertEqual(self.probe(ROW, other), "FAIL")

    def test_duplicate(self):
        self.assertEqual(self.probe(ROW, ROW), "FAIL")
