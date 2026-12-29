import tempfile
import unittest
from pathlib import Path

from agent_rules_sync import MARK, TARGETS, pick, sync


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "RULES.md").write_text("Use tabs.\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_writes_every_target(self):
        self.assertTrue(all(s == "written" for _, s in sync(self.root)))
        for rel in TARGETS.values():
            text = (self.root / rel).read_text(encoding="utf-8")
            self.assertIn("Use tabs.", text)
            self.assertIn(MARK, text)

    def test_cursor_gets_frontmatter(self):
        sync(self.root)
        self.assertTrue((self.root / TARGETS["cursor"]).read_text().startswith("---\n"))

    def test_windsurf_gets_always_on(self):
        sync(self.root)
        self.assertTrue((self.root / TARGETS["windsurf"]).read_text().startswith("---\ntrigger: always_on"))

    def test_second_run_is_ok(self):
        sync(self.root)
        self.assertTrue(all(s == "ok" for _, s in sync(self.root)))

    def test_check_finds_stale_and_changes_nothing(self):
        sync(self.root)
        (self.root / "RULES.md").write_text("Use spaces.\n", encoding="utf-8")
        self.assertTrue(all(s == "stale" for _, s in sync(self.root, check=True)))
        self.assertIn("Use tabs.", (self.root / "CLAUDE.md").read_text())

    def test_never_overwrites_hand_written_file(self):
        (self.root / "CLAUDE.md").write_text("my own notes", encoding="utf-8")
        status = dict(sync(self.root))
        self.assertEqual(status["CLAUDE.md"], "skipped")
        self.assertEqual((self.root / "CLAUDE.md").read_text(), "my own notes")

    def test_force_overwrites(self):
        (self.root / "CLAUDE.md").write_text("my own notes", encoding="utf-8")
        self.assertEqual(dict(sync(self.root, force=True))["CLAUDE.md"], "written")

    def test_only(self):
        self.assertEqual([r for r, _ in sync(self.root, only=["claude"])], ["CLAUDE.md"])

    def test_notepad_bom_is_not_copied(self):
        (self.root / "RULES.md").write_text("Use tabs.\n", encoding="utf-8-sig")
        sync(self.root)
        self.assertNotIn("\ufeff", (self.root / "CLAUDE.md").read_text(encoding="utf-8"))

    def test_only_section_goes_to_that_agent(self):
        rules = "# Rules\nUse tabs.\n## only: cursor, Claude\nBe short.\n### Why\nTokens.\n## Tests\nRun them.\n"
        for name in ("cursor", "claude"):
            self.assertEqual(pick(name, rules), "# Rules\nUse tabs.\nBe short.\n### Why\nTokens.\n## Tests\nRun them.\n")
        self.assertEqual(pick("codex", rules), "# Rules\nUse tabs.\n## Tests\nRun them.\n")

    def test_two_only_sections_in_a_row(self):
        rules = "## only: codex\nA\n## only: gemini\nB\n"
        self.assertEqual([pick(n, rules).strip() for n in ("codex", "gemini", "claude")], ["A", "B", ""])

    def test_code_blocks_are_not_headings(self):
        rules = "## only: codex\n```sh\n# a comment\n```\nstill codex\n# All\n~~~\n## only: nobody\n~~~\n"
        self.assertEqual(pick("claude", rules), "# All\n~~~\n## only: nobody\n~~~\n")
        self.assertIn("# a comment", pick("codex", rules))

    def test_unknown_agent_stops_before_writing(self):
        for heading in ("## only: curser", "## only:"):
            (self.root / "RULES.md").write_text(f"Hi\n{heading}\nx\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                sync(self.root, only=["claude"])
        self.assertFalse((self.root / "CLAUDE.md").exists())


if __name__ == "__main__":
    unittest.main()
