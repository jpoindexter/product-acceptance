import csv
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "codex home"
        self.pack = Path(tmp.name) / "weather pack"

    def cli(self, script, *args, error=None):
        result = subprocess.run(
            [sys.executable, ROOT / "scripts" / script, *args],
            env=dict(os.environ, HOME=str(self.home.parent), CODEX_HOME=str(self.home)),
            text=True, capture_output=True, cwd=self.home.parent)
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        return result.stdout

    def accept(self, *args, error=None):
        return self.cli("accept.py", *args, self.pack, error=error)

    def write(self, name, rows):
        path = self.pack / name
        header = path.read_text().splitlines()[0].split(",")
        with path.open("w", newline="") as stream:
            csv.writer(stream).writerows([header, *rows])

    def example(self):
        self.accept("new", "Weather")
        brief = self.pack / "brief.md"
        brief.write_text("# Weather\n" + brief.read_text().split("## Traceability")[1])
        with (self.pack / "coverage.csv").open() as stream:
            areas = list(csv.reader(stream))[1:]
        self.write("coverage.csv", [[k, q, "include" if k == "CORE" else "exclude",
                                     "Only city selection under review"] for k, q, *_ in areas])
        self.write("requirements.csv", [
            ["R1", "Show city", "brief 1", "include", ""],
            ["R2", "Keep city on failure", "brief 2", "include", ""],
            ["R3", "Retry", "brief 3", "include", ""]])
        self.rows = [
            [key, "CORE", "Select city", "Visitor", source, "first", path,
             given, action, result, "Read city label", "open", "", "", "", "", ""]
            for key, source, path, given, action, result in [
                ("CITY-1", "R1", "success", "Online", "Select A", "A shown"),
                ("CITY-2", "R2", "failure", "A shown offline", "Select B", "A remains"),
                ("CITY-3", "R1 R3", "recovery", "Online again", "Retry", "B shown")]]
        self.write("checks.csv", self.rows)

    def test_trace_missing_and_repair(self):
        self.example()
        self.rows[-1][4] = "R1"
        self.write("checks.csv", self.rows)
        self.accept("render")
        self.accept("check", error="R3 has no linked check")
        self.rows[-1][4] = "R1 R3"
        self.write("checks.csv", self.rows)
        self.accept("check", error="stale")
        self.accept("render")
        self.accept("check")
        report = (self.pack / "acceptance-criteria.md").read_text()
        self.assertIn("Checks: CITY-1, CITY-3", report)
        self.assertIn("3 open", report)

    def test_unknown_reference_and_missing_register(self):
        self.example()
        self.rows[0][4] = "R9"
        self.write("checks.csv", self.rows)
        self.accept("render", error="unknown or out-of-scope requirement R9")
        (self.pack / "requirements.csv").unlink()
        self.accept("render", error="Missing requirements.csv")

    def test_legacy_sources(self):
        self.example()
        (self.pack / "brief.md").write_text("# Prior format")
        (self.pack / "requirements.csv").unlink()
        self.rows[0][4] = "Old brief, page 2"
        self.write("checks.csv", self.rows)
        self.accept("render")
        self.assertIn("Legacy pack", self.accept("check"))

    def test_evidence_and_overwrite_protection(self):
        self.example()
        self.rows[0][11] = "passed"
        self.write("checks.csv", self.rows)
        self.accept("render", error="missing candidate")
        self.rows[0][12:15] = ["A", "Reviewer", "A shown"]
        self.write("checks.csv", self.rows)
        self.accept("render", error="missing evidence")
        self.rows[0][15] = "fixture/1"
        self.write("checks.csv", self.rows)
        report = self.pack / "acceptance-criteria.md"
        report.write_text("Personal notes")
        self.accept("render", error="unrelated report")
        self.accept("new", "Another", error="HOLD")
        self.assertEqual(report.read_text(), "Personal notes")

    def test_installer(self):
        self.cli("install.py")
        self.assertIn("0 new links", self.cli("install.py"))
        names = {p.parent.name for folder in ("skills", ".companions")
                 for p in (ROOT / folder).glob("*/SKILL.md")}
        catalog = (ROOT / "references/catalog.md").read_text()
        self.assertEqual(names, set(re.findall(r"\[\x60\$([a-z0-9-]+)\x60\]", catalog)))
        for name in names | {"product-acceptance"}:
            entry = self.home / "skills" / name / "SKILL.md"
            self.assertIn(f"\nname: {name}\n", entry.read_text())
        self.assertEqual(len(names), 208)
        routes = (ROOT / "references/routing.md").read_text()
        routed = set(re.findall(r"`(mst-[a-z0-9-]+)`", routes))
        self.assertTrue({"mst-action-state", "mst-four-point", "mst-odt-rules"} <= routed)
        self.assertFalse(routed - names)
        for name in names:
            if name.startswith("mst-"):
                skill = (ROOT / "skills" / name / "SKILL.md").read_text()
                pages = re.search(r"PDF pages ([0-9–, ]+)\.", skill).group(1)
                for span in pages.split(", "):
                    first, last = map(int, span.split("–"))
                    self.assertTrue(16 <= first <= last <= 259, name)

    def test_modern_examples_expose_wrong_decisions(self):
        examples = (ROOT / "references/modern-examples.md").read_text()
        rows = [[cell.strip() for cell in line.strip("|").split("|")]
                for line in examples.splitlines() if line.startswith("| ")]
        queue = {int(row[1]): row[3] for row in rows if re.fullmatch(r"Q[0-9]+", row[0])}
        self.assertEqual(len(queue), 4)
        for pages, result in queue.items():
            self.assertEqual(result, "Long" if pages > 12 else "Standard")
        for wrong in (lambda p: p >= 12, lambda p: p >= 14, lambda p: p == 13, lambda p: p != 12):
            self.assertTrue(any(wrong(p) != (p > 12) for p in queue))

        warning = {(int(row[0]), int(row[1])): row[2] for row in rows if row[0].isdigit()}
        self.assertEqual(len(warning), 6)
        for (pages, slots), result in warning.items():
            self.assertEqual(result, "Yes" if pages > 12 and slots <= 3 else "No")
        for wrong in (lambda p, s: p >= 12 and s <= 3,
                      lambda p, s: p > 12 and s < 3,
                      lambda p, s: p > 12 or s <= 3):
            self.assertTrue(any(wrong(p, s) != (v == "Yes") for (p, s), v in warning.items()))

    def test_shared_companion_has_one_source(self):
        name = "factory-verify"
        shared = self.home.parent / ".agents" / "skills" / name
        shared.mkdir(parents=True)
        (shared / "SKILL.md").write_bytes((ROOT / ".companions" / name / "SKILL.md").read_bytes())
        self.cli("install.py")
        self.assertEqual((self.home / "skills" / name).resolve(), shared.resolve())
        self.assertIn("0 new links", self.cli("install.py"))

    def test_conflict_prevents_partial_install(self):
        other = self.home / "skills" / "istqb-trace"
        other.mkdir(parents=True)
        self.cli("install.py", error="Conflict")
        self.assertEqual(list(other.parent.iterdir()), [other])
        self.assertFalse(other.is_symlink())


if __name__ == "__main__":
    unittest.main()
