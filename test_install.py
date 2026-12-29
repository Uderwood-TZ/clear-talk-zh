import hashlib
import tempfile
import unittest
from pathlib import Path

import install


class OfflineInstall(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.agent = self.home / "AGENTS.md"
        self.old = b"\xef\xbb\xbf# Existing instructions\r\nKeep me."
        self.agent.write_bytes(self.old)
        (self.home / "config.toml").write_bytes(b"# unchanged\n")

    def test_round_trip(self):
        install.install(self.home)
        installed = self.agent.read_bytes()
        self.assertEqual(installed, self.old + install.global_block())
        install.install(self.home)
        install.install(self.home, "check")
        self.assertEqual(self.agent.read_bytes(), installed)
        self.agent.write_bytes(installed + b"\n# Later notes\n")
        install.install(self.home, "uninstall")
        self.assertEqual(self.agent.read_bytes(), self.old + b"\n# Later notes\n")
        self.assertEqual((self.home / "config.toml").read_bytes(), b"# unchanged\n")
        self.assertFalse(any((self.home / "skills").iterdir()))

    def test_modified_skills_are_not_removed(self):
        install.install(self.home)
        path = self.home / "skills/talk-normal/SKILL.md"
        path.write_bytes(b"my edits")
        before = self.agent.read_bytes()
        with self.assertRaises(ValueError):
            install.install(self.home, "uninstall")
        self.assertEqual(path.read_bytes(), b"my edits")
        self.assertEqual(self.agent.read_bytes(), before)

    def test_dry_run_and_override(self):
        blank = self.home / "new"
        install.install(blank, "dry-run")
        self.assertFalse(blank.exists())
        (self.home / "AGENTS.override.md").write_bytes(b"other")
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(self.old, self.agent.read_bytes())

    def test_edited_rules(self):
        install.install(self.home)
        updated = self.agent.read_bytes().replace(install.END, b"My notes\n" + install.END)
        self.agent.write_bytes(updated)
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(updated, self.agent.read_bytes())

    def test_existing_skill(self):
        path = self.home / "skills/humanizer-zh"
        path.mkdir(parents=True)
        (path / "notes").write_bytes(b"local")
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(self.agent.read_bytes(), self.old)
        self.assertFalse((self.home / "skills/clear-talk-zh").exists())

    def test_upstream_files(self):
        # Git blob IDs for the versions linked in README.
        cases = {
            "talk-normal/references/prompt.md": "a805b42f959e24f3a404d39e20f1213647fc532f",
            "humanizer-zh/SKILL.md": "ef07b54da21a41d4a7e4fe0b0afb928f597eb684",
        }
        for name, expected in cases.items():
            data = (install.ROOT / "skills" / name).read_bytes()
            header = b"blob " + str(len(data)).encode("ascii") + b"\0"
            self.assertEqual(hashlib.sha1(header + data).hexdigest(), expected)


if __name__ == "__main__":
    unittest.main()
