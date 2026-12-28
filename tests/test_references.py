# ABOUTME: Verifies the changelog reference check with real Markdown files and the CLI.
# ABOUTME: Covers dates, shared snippets, procedure variants and advisory annotations.
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "references.py"


class ReferenceCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, name, body):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(body, encoding="utf-8")

    def check(self, *cycles):
        result = subprocess.run(
            [sys.executable, str(CHECKER), "--actions", *cycles],
            cwd=self.root, capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stderr, "")
        return result.stdout.splitlines()

    def test_advisory(self):
        cycle = "docs/changelog/2026/2612.md"
        self.write(cycle, "- Amended `MIPAK5C`\n    - Waypoint `AKELA` changed to `URKID`.\n")
        self.write("docs/aerodromes/field.md", "MIPAK #C and MIPAK5C\nMIPAK #P\nFAKELA\nAKELA.\n")
        self.write("docs/changelog/2025/2502.md", "AKELA")
        self.write("docs/contribute/markdown-examples.md", "AKELA")
        self.write("docs/events/positions.md", "AKELA")
        lines = self.check(cycle)
        warnings = [line for line in lines if line.startswith("::warning")]
        self.assertEqual(len(warnings), 2)
        self.assertIn("file=docs/aerodromes/field.md,line=1::", warnings[0])
        self.assertIn("MIPAK5C", warnings[0])
        self.assertIn("line=4::", warnings[1])
        self.assertIn("AKELA", warnings[1])

    def test_multiple_releases_and_shared_content(self):
        domestic = "docs/changelog/2026/2606b.md"
        oceanic = "docs/changelog/oceanic/2025/2511.md"
        self.write(domestic, "- Standard route `HNWP2`\n")
        self.write(oceanic, "- Fix `LOVTA`\n")
        self.write("docs/oceanic/index.md", '--8<-- "includes/sector.md"\nHNWP3\nHNWP2')
        self.write("includes/sector.md", '--8<-- "includes/limits.md"')
        self.write("includes/limits.md", 'LOVTA\n--8<-- "includes/sector.md"')
        self.write("includes/unrelated.md", "LOVTA")
        lines = self.check(domestic, oceanic)
        warnings = [line for line in lines if line.startswith("::warning")]
        self.assertEqual(len(warnings), 2)
        self.assertIn("docs/oceanic/index.md,line=3", warnings[0])
        self.assertIn("includes/limits.md,line=1", warnings[1])
        self.assertIn("2511.md", warnings[1])

    def test_no_candidates(self):
        path = "docs/changelog/2026/2603.md"
        self.write(path, "## Data Changes\nNo change.\n")
        self.assertFalse(any("::warning" in line for line in self.check(path)))


if __name__ == "__main__":
    unittest.main()
