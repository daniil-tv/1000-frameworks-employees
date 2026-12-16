import json
import tempfile
import unittest
from pathlib import Path
from scripts.project import PRE, fingerprint, init, preflight, review, utc
from scripts.check_site import check

HOME = "https://example.org/"


def generate(folder, count):
    build = folder / "dist"
    build.mkdir()
    urls = [HOME] + [HOME + str(i) + "/" for i in range(1, count)]
    (folder / "registry.json").write_text(json.dumps(urls))
    (build / "sitemap.xml").write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>")
    for i, url in enumerate(urls):
        path = build / url[len(HOME):] / "index.html"
        path.parent.mkdir(exist_ok=True)
        path.write_text(f'<title>Service {i}</title><meta name="description" content="Terms {i}">'
                        f'<link rel="canonical" href="{url}"><h1 id="terms">Terms {i}</h1>'
                        f'<a href="{urls[(i+1) % count]}#terms">Next</a>')
    return build


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "private"
        init(self.folder)
        self.build = generate(self.folder, 3)
        self.home = self.build / "index.html"
        self.project = self.folder / "project.json"

    def run_checks(self):
        return check(self.folder / "registry.json", self.build, full=True)

    def test_inventory(self):
        self.assertEqual(self.run_checks()["reachable"], 3)

    def test_orphan_cycle(self):
        self.home.write_text(self.home.read_text().replace("/1/", "/"))
        self.assertEqual(sum("Unreachable" in e for e in self.run_checks()["errors"]), 2)

    def test_broken_targets(self):
        self.home.write_text(self.home.read_text() + '<a href="/gone/">X</a>'
                             '<a href="#missing">Y</a><script src="/gone.js"></script>')
        self.assertEqual(len(self.run_checks()["errors"]), 3)

    def test_duplicate_title(self):
        self.home.write_text(self.home.read_text().replace("Service 0", "Service 1"))
        self.assertIn("Duplicate title", self.run_checks()["errors"][0])

    def test_unregistered(self):
        (self.build / "draft.html").write_text("Draft")
        self.assertEqual(self.run_checks()["status"], "WARN")

    def test_protect_ledger(self):
        with self.assertRaises(FileExistsError):
            init(self.folder)

    def test_static_pass_is_insufficient(self):
        report = preflight(self.folder, self.build)
        self.assertEqual(report["static"]["status"], "PASS")
        self.assertEqual(report["status"], "BLOCKED")

    def test_evidence(self):
        data = json.loads(self.project.read_text())
        data.update(goal="Sales", conversion="Order", market="Local", revision="v1")
        data["reviewed_build"] = fingerprint(self.folder, self.build)
        for key in PRE:
            data["reviews"][key].update(status="PASS", evidence=key, reviewer="Test",
                                        revision="v1", utc=utc(), observed="Fixture complete")
            (self.folder / "evidence" / key).write_text("Test evidence for " + key)
        self.project.write_text(json.dumps(data))
        self.assertEqual(preflight(self.folder, self.build)["status"], "READY_FOR_OWNER_REVIEW")
        original = self.home.read_text()
        self.home.write_text(original + "<p>Different offer</p>")
        self.assertEqual(preflight(self.folder, self.build)["status"], "BLOCKED")
        self.home.write_text(original)
        (self.folder / "evidence" / PRE[1]).unlink()
        self.assertEqual(preflight(self.folder, self.build)["status"], "BLOCKED")
        data["revision"] = "v2"
        self.project.write_text(json.dumps(data))
        self.assertEqual(review(self.folder)["issues"][PRE[0]], "Stale review")

    def test_scale(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            build = generate(folder, 1000)
            report = check(folder / "registry.json", build, full=True)
            self.assertEqual((report["status"], report["html_read"], report["reachable"]),
                             ("PASS", 1000, 1000))
