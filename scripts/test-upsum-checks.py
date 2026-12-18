"""Tests for upsum's pre-publish checks (skills/upsum/scripts/checks.py). Stdlib only.

  python scripts/test-upsum-checks.py

Builds a small committed git repository in a temporary folder and checks the
exit-code contract: 0 when every check ran and saw everything in its stated
scope, 1 when a check could not run or ran partially blind, 2 when the script
failed. Needs git on PATH.
"""
import contextlib
import importlib.util
import io
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKS = ROOT / "skills" / "upsum" / "scripts" / "checks.py"
GIT = shutil.which("git")


def load_checks():
    spec = importlib.util.spec_from_file_location("upsum_checks", CHECKS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_main(mod, root):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = mod.main(["checks.py", str(root)])
    return code, buf.getvalue()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def make_repo(root):
    """A repository every check can measure: a README install command, one
    skill with frontmatter and a licence, a non-markdown file, a fenced block,
    everything committed."""
    write(root / "README.md", "# Demo\n\nInstall:\n\n```bash\ncp -r skills/demo ~/.claude/skills/\n```\n")
    write(root / "skills" / "demo" / "SKILL.md",
          "---\nname: demo\ndescription: A demo skill for the checks test.\n---\n\n# Demo\n\nNo fences here.\n")
    write(root / "skills" / "demo" / "LICENSE.md", "# License\n\nCC BY 4.0.\n")
    write(root / "scripts" / "tool.py", "print('hello')\n")
    git = [GIT, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
           "-c", "core.autocrlf=false"]
    subprocess.run([GIT, "init", "-q", "-b", "main", str(root)], check=True)
    subprocess.run(git + ["-C", str(root), "add", "-A"], check=True)
    subprocess.run(git + ["-C", str(root), "commit", "-q", "-m", "init"], check=True)


@unittest.skipUnless(GIT, "git not on PATH")
class ExitCodes(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        make_repo(self.repo)
        self.mod = load_checks()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_file_without_fences_is_not_reported_fenced(self):
        res = self.mod.check_inside_baseball(self.repo)
        notes = list(res.blind) + list(getattr(res, "scope", []))
        # README.md is the one file with a fence; SKILL.md and LICENSE.md have none.
        self.assertIn("fenced blocks unscanned in 1", notes)

    def test_remote_not_contacted_does_not_make_repo_state_blind(self):
        res = self.mod.check_repo_state(self.repo)
        self.assertIsNone(res.unmeasured)
        self.assertEqual(res.blind, [])

    def test_declared_scope_does_not_make_inside_baseball_blind(self):
        res = self.mod.check_inside_baseball(self.repo)
        self.assertIsNone(res.unmeasured)
        self.assertEqual(res.blind, [])

    @unittest.skipIf(load_checks().yaml is None, "PyYAML absent: skill health runs partially blind by design")
    def test_every_check_measured_exits_0(self):
        code, out = run_main(self.mod, self.repo)
        self.assertEqual(code, 0, out)
        self.assertIn("4/4 checks ran", out)

    def test_partially_blind_check_exits_1(self):
        self.mod.yaml = None
        code, out = run_main(self.mod, self.repo)
        self.assertEqual(code, 1, out)
        self.assertIn("Ran partially blind: skill health", out)

    def test_unmeasured_check_exits_1(self):
        (self.repo / "README.md").unlink()
        code, out = run_main(self.mod, self.repo)
        self.assertEqual(code, 1, out)
        self.assertIn("Did not run: credit travel", out)

    def test_findings_do_not_change_the_exit_code(self):
        write(self.repo / "NOTES.md", "See C:\\Users\\someone\\private\\notes.md and Rule 7.\n")
        res = self.mod.check_inside_baseball(self.repo)
        self.assertTrue(res.findings)
        code, _ = run_main(self.mod, self.repo)
        self.assertIn(code, (0, 1))
        if self.mod.yaml is not None:
            self.assertEqual(code, 0)

    def test_missing_directory_exits_2(self):
        code, _ = run_main(self.mod, self.tmp / "absent")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
