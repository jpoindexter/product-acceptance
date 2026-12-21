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
        self.assertEqual(len(names), 573)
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

    def test_evals_catalog(self):
        catalog = (ROOT / "references/catalog.md").read_text()
        routes = (ROOT / "references/routing.md").read_text()
        members = {p.parent.name: p for p in (ROOT / "skills").glob("evals-*/SKILL.md")}
        self.assertEqual(len(members), 129)
        self.assertFalse(set(re.findall(r"`(evals-[a-z0-9-]+)`", routes)) - members.keys())
        chapters = set()
        for name, skill in members.items():
            entry = skill.read_text()
            chapter, pages = re.search(r"chapter (\d+), PDF pages ([0-9–, ]+)\.", entry).groups()
            chapters.add(int(chapter))
            for span in pages.split(", "):
                ends = list(map(int, span.split("–")))
                self.assertTrue(16 <= ends[0] <= ends[-1] <= 223, name)
            rows = [line for line in catalog.splitlines() if f"[`${name}`]" in line]
            self.assertEqual(len(rows), 1, name)
            href = re.search(r"\]\(([^)]+)\)", rows[0]).group(1)
            self.assertTrue((ROOT / "references" / href).samefile(skill), name)
            self.assertEqual(rows[0].strip("|").split("|")[-1].strip(), pages)
        self.assertEqual(chapters, set(range(1, 13)))

    def test_ai_examples(self):
        examples = (ROOT / "references/evals-examples.md").read_text()
        rows = [[s.strip() for s in line.strip("|").split("|")]
                for line in examples.splitlines() if line.startswith("| ")]
        counts = {r[0]: list(map(int, r[1:])) for r in rows if r[0] in ("Pass", "Fail")}
        tp, fn = counts["Pass"]
        fp, tn = counts["Fail"]
        sensitivity = tp / (tp + fn)
        specificity = tn / (tn + fp)
        corrected = (152 / 200 + specificity - 1) / (sensitivity + specificity - 1)
        self.assertAlmostEqual(corrected, 0.80)
        tiers = [(float(r[0]), int(r[1]), int(r[2])) for r in rows if r[0].startswith("0.")]
        total = correct = 0
        feasible = []
        for threshold, n, matches in sorted(tiers, reverse=True):
            total += n
            correct += matches
            if correct / total >= 0.90:
                feasible.append((threshold, total))
        self.assertEqual(feasible, [(0.96, 8)])

        self.accept("new", "Edition lookup")
        brief = self.pack / "brief.md"
        brief.write_text("# Edition lookup\n" + brief.read_text().split("## Traceability")[1])
        with (self.pack / "coverage.csv").open() as stream:
            areas = list(csv.reader(stream))[1:]
        self.write("coverage.csv", [[k, q, "include" if k == "AI" else "exclude",
                                     "" if k == "AI" else "Fixture only exercises edition evidence"]
                                    for k, q, *_ in areas])
        self.write("requirements.csv", [["R-EDITION", "Use the selected edition", "Brief v1", "include", ""]])
        cases = [[key, "AI", "Edition lookup", "Reader", "R-EDITION", "first", path,
                  given, "Ask about the selected edition", expected, proof, "open", "", "", "", "", ""]
                 for key, path, given, expected, proof in (r for r in rows if r[0].startswith("ED-"))]
        self.assertEqual(len(cases), 3)
        self.write("checks.csv", cases)
        self.accept("render")
        self.accept("check")
        report = (self.pack / "acceptance-criteria.md").read_text()
        for case in cases:
            self.assertIn(case[0], report)
            self.assertIn(case[9], report)

    def test_loop_catalog_and_pattern_index(self):
        refs = ROOT / "references"
        catalog = (refs / "catalog.md").read_text()
        routes = (refs / "routing.md").read_text()
        members = {p.parent.name: p for p in (ROOT / "skills").glob("loopeng-*/SKILL.md")}
        self.assertEqual(len(members), 178)
        self.assertFalse(set(re.findall(r"`(loopeng-[a-z0-9-]+)`", routes)) - members.keys())
        chapters = set()
        for name, path in members.items():
            body = path.read_text()
            section, pages = re.search(
                r"(chapter \d+|appendix [A-G]), PDF pages ([0-9–, ]+)\.", body).groups()
            chapters.add(section)
            for span in pages.split(", "):
                ends = list(map(int, span.split("–")))
                self.assertTrue(6 <= ends[0] <= ends[-1] <= 331, name)
            entry, = [line for line in catalog.splitlines() if f"[`${name}`]" in line]
            self.assertTrue((refs / re.search(r"\]\(([^)]+)\)", entry).group(1)).samefile(path))
            self.assertEqual(entry.strip("|").split("|")[-1].strip(), pages)
        self.assertTrue({f"chapter {n}" for n in range(1, 21)} <= chapters)
        index = (refs / "loop-patterns.md").read_text()
        ids = []
        destinations = set()
        for line in index.splitlines():
            if not re.match(r"^\| \d+ ", line):
                continue
            number, page, link, question = (s.strip() for s in line.strip("|").split("|"))
            ids.append(int(number))
            self.assertTrue(284 <= int(page) <= 299)
            name, target = re.fullmatch(r"\[`\$([a-z0-9-]+)`\]\(([^)]+)\)", link).groups()
            self.assertTrue((refs / target).samefile(ROOT / "skills" / name / "SKILL.md"))
            self.assertTrue(question)
            destinations.add(name)
        self.assertEqual(ids, list(range(1, 101)))
        self.assertEqual(len(destinations), 100)

    def test_loop_examples(self):
        examples = (ROOT / "references/loop-examples.md").read_text()
        rows = [[s.strip() for s in line.strip("|").split("|")]
                for line in examples.splitlines() if line.startswith("| ")]
        costs = [r for r in rows if re.fullmatch(r"B\d+", r[0])]
        self.assertEqual(len(costs), 4)
        for key, limit, settled, outstanding, reserve, proposed, admit in costs:
            available = int(limit) - int(settled) - int(outstanding) - int(reserve)
            self.assertEqual(admit == "yes", proposed.isdigit() and int(proposed) <= available, key)
        submissions = {r[0]: int(r[3]) for r in rows if re.fullmatch(r"P\d+", r[0])}
        self.assertEqual(submissions, {"P1": 0, "P2": 0, "P3": 1, "P4": 0})
        self.accept("new", "Print queue")
        brief = self.pack / "brief.md"
        brief.write_text("# Print queue\\n" + brief.read_text().split("## Traceability")[1])
        with (self.pack / "coverage.csv").open() as stream:
            areas = list(csv.reader(stream))[1:]
        self.write("coverage.csv", [[k, q, "include" if k == "AUTOMATE" else "exclude",
                                     "" if k == "AUTOMATE" else "Only submission in scope"]
                                    for k, q, *_ in areas])
        self.write("requirements.csv", [
            ["R-ONCE", "Queue the approved revision at most once", "Fixture 1", "include", ""],
            ["R-RESUME", "Reconcile a lost reply", "Fixture 1", "include", ""]])
        checks = [[key, "AUTOMATE", "Queue one job", "Print operator", source, "first", path,
                   given, action, result, proof, "open", "", "", "", "", ""]
                  for key, source, path, given, action, result, proof in
                  (r for r in rows if r[0].startswith("PR-"))]
        self.assertEqual(len(checks), 4)
        self.write("checks.csv", checks)
        self.accept("render")
        self.accept("check")
        report = (self.pack / "acceptance-criteria.md").read_text()
        for row in checks:
            self.assertIn(row[0], report)
            self.assertIn(row[9], report)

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
