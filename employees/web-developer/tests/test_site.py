import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_site.py"
URL = "https://example.org/"
HTML = ('<title>Delivery</title><meta name="description" content="Rates">'
        f'<link rel="canonical" href="{URL}"><h1>Delivery <span>rates</span></h1>')


class SiteTest(unittest.TestCase):
    def probe(self, code, html=HTML, urls=(URL,), registry=(URL,)):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "registry.json").write_text(json.dumps(registry))
            if html is not None:
                (root / "index.html").write_text(html)
            xml = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
            (root / "sitemap.xml").write_text(
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + xml + "</urlset>")
            run = subprocess.run([sys.executable, SCRIPT, root / "registry.json", root],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, code, run.stderr + run.stdout)
            report = json.loads(run.stdout)
            self.assertEqual(report["status"], ["PASS", "FAIL", "BLOCKED"][code])
            return " ".join(report["errors"])

    def test_valid(self):
        self.probe(0)

    def test_noindex(self):
        self.assertIn("blocked", self.probe(1, HTML + '<meta name="robots" content="NOINDEX, follow">'))

    def test_missing_url(self):
        self.assertIn("Missing from sitemap", self.probe(1, urls=[]))

    def test_duplicate(self):
        self.assertIn("Duplicate", self.probe(1, urls=[URL, URL]))

    def test_unexpected(self):
        self.assertIn("Unexpected", self.probe(1, urls=[URL, URL + "draft/"]))

    def test_missing_file(self):
        self.assertIn("Missing HTML", self.probe(1, None))

    def test_canonical(self):
        self.assertIn("Canonical mismatch", self.probe(1, HTML.replace(URL, URL + "other/")))

    def test_empty_fields(self):
        for field in ("title", "description", "h1"):
            self.assertIn(field, self.probe(1, ""))

    def test_unsupported(self):
        self.probe(2, registry=["/relative/"])
