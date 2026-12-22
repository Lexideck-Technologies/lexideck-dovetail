"""Pipe tests for the plugin hooks (hooks/). Stdlib only.

  python scripts/test-hooks.py

Runs each hook the way Claude Code does, through hooks/run-hook.cmd under bash
(the subagent-composition hook is a one-line echo, run as its command string),
with a JSON event on stdin, and checks the output. Needs bash on PATH.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOKS = ROOT / "hooks"
def _find_bash():
    found = shutil.which("bash")
    if os.name == "nt":
        is_wsl_stub = found and any(p in found.lower() for p in ("\\system32\\bash.exe", "\\windowsapps\\bash.exe"))
        if not found or is_wsl_stub:
            for base in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"),
                         os.path.join(os.environ.get("LocalAppData", ""), "Programs")):
                if not base:
                    continue
                candidate = Path(base) / "Git" / "bin" / "bash.exe"
                if candidate.is_file():
                    return str(candidate)
    return found


BASH = _find_bash()


def run(args, event=None, env=None):
    e = dict(os.environ)
    e.pop("LEXIDECK_DOVETAIL_EVIDENCE_FIRST", None)  # a host may set the opt-out; tests set it themselves
    e.update(env or {})
    r = subprocess.run([BASH, str(HOOKS / "run-hook.cmd"), *args], input=json.dumps(event or {}).encode(),
                       capture_output=True, env=e, timeout=30)
    return r.returncode, r.stdout.decode("utf-8")


def ctx(out):
    out = out.strip()
    if not out:
        return None
    obj = json.loads(out)
    assert "permissionDecision" not in json.dumps(obj), out
    return obj["hookSpecificOutput"]["additionalContext"]


def milestones(code="⬜", results="⬜"):
    return ("# Milestones\n\n## Build\n\n- ✅ Parser.\n- " + code + " Code panel.\n\n## Test\n\n- " + results
            + " Results panel.\n")


@unittest.skipUnless(BASH, "bash not on PATH")
class SessionStart(unittest.TestCase):
    def test_injects_the_text_byte_for_byte(self):
        code, out = run(["session-start"])
        self.assertEqual(code, 0)
        self.assertEqual(ctx(out), (HOOKS / "evidence-first.md").read_text(encoding="utf-8").rstrip("\n"))

    def test_opt_out_is_silent(self):
        code, out = run(["session-start"], env={"LEXIDECK_DOVETAIL_EVIDENCE_FIRST": "0"})
        self.assertEqual((code, out.strip()), (0, ""))


@unittest.skipUnless(BASH, "bash not on PATH")
class ProjectDev(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.session = uuid.uuid4().hex
        self.write_config()
        (self.dir / "MILESTONES.md").write_text(milestones(), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write_config(self, text=None):
        cfg = {"milestones": "MILESTONES.md", "runs_root": ".", "result_run_patterns": [r"python \S*bench\S*\.py"],
               "stages": {"code": "Code panel", "results": "Results panel"}}
        (self.dir / "project-dev.json").write_text(text if text is not None else json.dumps(cfg), encoding="utf-8")

    def bash_event(self, command, session=None):
        return {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(self.dir),
                "session_id": session or self.session}

    def test_code_open_reminds_once_per_session(self):
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertIn("code panel (stage 3) is open", ctx(out))
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertIsNone(ctx(out))

    def test_probe_without_artifact_is_silent(self):
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py"))
        self.assertIsNone(ctx(out))

    def test_non_matching_command_is_silent(self):
        _, out = run(["project-dev", "run"], self.bash_event("python other.py > x.txt"))
        self.assertIsNone(ctx(out))

    def test_results_open_without_and_with_prereg(self):
        (self.dir / "MILESTONES.md").write_text(milestones(code="✅"), encoding="utf-8")
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py > r.txt"))
        self.assertIn("no stage 4 pre-registration", ctx(out))
        (self.dir / "PREREG_2026-12-06.md").write_text("x", encoding="utf-8")
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py > r.txt"))
        self.assertIn("results panel (stage 4) audits", ctx(out))

    def test_all_closed_is_silent(self):
        (self.dir / "MILESTONES.md").write_text(milestones(code="✅", results="✅"), encoding="utf-8")
        _, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertIsNone(ctx(out))

    def test_no_config_is_silent(self):
        (self.dir / "project-dev.json").unlink()
        code, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertEqual((code, ctx(out)), (0, None))

    def test_malformed_config_fails_open(self):
        self.write_config("{not json")
        code, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertEqual((code, ctx(out)), (0, None))

    def test_missing_milestones_fails_open(self):
        (self.dir / "MILESTONES.md").unlink()
        code, out = run(["project-dev", "run"], self.bash_event("python bench.py --out r.json"))
        self.assertEqual((code, ctx(out)), (0, None))

    def edit_event(self, old, new):
        return {"tool_name": "Edit", "session_id": self.session, "cwd": str(self.dir),
                "tool_input": {"file_path": str(self.dir / "MILESTONES.md"), "old_string": old, "new_string": new}}

    def test_panel_box_checked_without_outcome(self):
        (self.dir / "MILESTONES.md").write_text(milestones(code="✅"), encoding="utf-8")
        _, out = run(["project-dev", "milestones"], self.edit_event("- ⬜ Code panel.", "- ✅ Code panel."))
        self.assertIn("no OUTCOME.md is in code-audit/run/", ctx(out))

    def test_panel_box_checked_with_outcome_is_silent(self):
        (self.dir / "code-audit" / "run").mkdir(parents=True)
        (self.dir / "code-audit" / "run" / "OUTCOME.md").write_text("x", encoding="utf-8")
        (self.dir / "MILESTONES.md").write_text(milestones(code="✅"), encoding="utf-8")
        _, out = run(["project-dev", "milestones"], self.edit_event("- ⬜ Code panel.", "- ✅ Code panel."))
        self.assertIsNone(ctx(out))

    def test_removed_milestone_line(self):
        (self.dir / "MILESTONES.md").write_text(milestones().replace("- ✅ Parser.\n", ""), encoding="utf-8")
        _, out = run(["project-dev", "milestones"], self.edit_event("- ✅ Parser.\n- ⬜ Code panel.", "- ⬜ Code panel."))
        self.assertIn("milestone line was removed", ctx(out))

    def test_replaced_milestone_line_is_a_removal(self):
        (self.dir / "MILESTONES.md").write_text(milestones().replace("- ⬜ Code panel.", "- ⬜ Other panel."),
                                                encoding="utf-8")
        _, out = run(["project-dev", "milestones"], self.edit_event("- ⬜ Code panel.", "- ⬜ Other panel."))
        self.assertIn("milestone line was removed", ctx(out))

    def test_box_closed_with_evidence_is_not_a_removal(self):
        (self.dir / "code-audit" / "run").mkdir(parents=True)
        (self.dir / "code-audit" / "run" / "OUTCOME.md").write_text("x", encoding="utf-8")
        closed = "- ✅ Code panel. Evidence: code-audit/run/OUTCOME.md."
        (self.dir / "MILESTONES.md").write_text(milestones().replace("- ⬜ Code panel.", closed), encoding="utf-8")
        _, out = run(["project-dev", "milestones"], self.edit_event("- ⬜ Code panel.", closed))
        self.assertIsNone(ctx(out))

    def test_other_file_is_silent(self):
        ev = self.edit_event("a", "b")
        ev["tool_input"]["file_path"] = str(self.dir / "SPEC.md")
        _, out = run(["project-dev", "milestones"], ev)
        self.assertIsNone(ctx(out))


def expansion_hook(path):
    entry = json.loads(path.read_text(encoding="utf-8"))["hooks"]["UserPromptExpansion"][0]
    return entry["matcher"], entry["hooks"][0]["command"]


@unittest.skipUnless(BASH, "bash not on PATH")
class SubagentCompositionExpansion(unittest.TestCase):
    """The UserPromptExpansion hook: matcher on command_name, then the echoed directive, piped like the others."""

    def setUp(self):
        self.matcher, self.command = expansion_hook(HOOKS / "hooks.json")

    def test_matcher_takes_bare_and_plugin_names_only(self):
        # A matcher with ":" or "^" is a JavaScript regex; Python's re reads this one the same way.
        for name in ("subagent-composition", "lexideck-dovetail:subagent-composition"):
            self.assertTrue(re.search(self.matcher, name), name)
        for name in ("lexideck-dovetail:judge-composition", "other:subagent-composition", "subagent-composition-x"):
            self.assertFalse(re.search(self.matcher, name), name)

    def test_injects_the_companion_directive(self):
        event = {"hook_event_name": "UserPromptExpansion", "expansion_type": "slash_command",
                 "command_name": "lexideck-dovetail:subagent-composition", "command_source": "plugin"}
        r = subprocess.run([BASH, "-c", self.command], input=json.dumps(event).encode(), capture_output=True, timeout=30)
        self.assertEqual(r.returncode, 0)
        obj = json.loads(r.stdout.decode("utf-8"))
        self.assertEqual(obj["hookSpecificOutput"]["hookEventName"], "UserPromptExpansion")
        self.assertNotIn("decision", obj)
        text = ctx(r.stdout.decode("utf-8"))
        self.assertIn("prompt-engineering", text)
        self.assertIn("hypershot-protocol", text)

    def test_same_directive_as_the_skill_copy(self):
        _, nested = expansion_hook(ROOT / "skills" / "subagent-composition" / "hooks" / "hooks.json")
        self.assertEqual(self.command, nested)


if __name__ == "__main__":
    unittest.main(verbosity=2)
