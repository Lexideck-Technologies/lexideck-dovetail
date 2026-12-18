# project-dev hooks: design note

Design of 5 December 2026. Hooks 1 and 2 are built in `hooks/project_dev_hooks.py` and ship with the plugin (6 December 2026), pipe-tested by `scripts/test-hooks.py`. Hook 3 is not built: seats now run headless, so the spawn reminder it describes has little left to catch.

## What the hooks are for

They remind and route. They tell the agent which stage is open and which panel comes next, at the moment it matters. They do not judge, and they cannot tell whether a panel was any good. The panel and its record do that.

## The one hard rule

No hook denies a tool call. No hook sets `permissionDecision` at all, so the normal permission flow is untouched (setting "allow" would also skip permission prompts, which is not this hook's business). Every output is `additionalContext` only, and every error path exits 0 with no output. A hook that cannot read its config or the milestones file stays silent.

## Per-project config

A small file beside the project docs, `project-dev.json`, so the hook knows nothing project-specific in code:

```json
{
  "milestones": "{Path_To_MILESTONES.md}",
  "runs_root": "{Path_To_Stage_Records}",
  "result_run_patterns": ["{Regex_For_A_Result_Bearing_Run_Command}"],
  "stages": {
    "map":     "{Exact_Start_Of_The_Stage_1_Panel_Milestone_Line}",
    "docs":    "{Exact_Start_Of_The_Stage_2_Panel_Milestone_Line}",
    "code":    "{Exact_Start_Of_The_Stage_3_Panel_Milestone_Line}",
    "results": "{Exact_Start_Of_The_Stage_4_Panel_Milestone_Line}"
  }
}
```

Stage state is read from the box on each named line: ⬜ open, ✅ closed. The hook finds the config by searching upward from the working folder (run reminder) or the edited file (milestone reminder).

## Hook 1: run reminder

- Event: PreToolUse, matcher `Bash|PowerShell`.
- Fires when the command matches a `result_run_patterns` entry and leaves an artifact (an output path, a redirect, `tee`, `Out-File`), for example a `--out` flag or a `>` redirect. Probe runs with no artifact get nothing.
- States it reports (message text: `run_hook` in `hooks/project_dev_hooks.py`):
  - code panel open;
  - code panel closed, results panel open, no pre-registration found under the runs root;
  - code panel closed, results panel open, pre-registration found;
  - all closed: nothing.
- Fires at most once per session per project per state, tracked in a temp file keyed by `session_id`, so it is a reminder and not noise.

## Hook 2: milestone reminder

- Event: PostToolUse, matcher `Write|Edit`, only when the file is a configured `MILESTONES.md`.
- Fires when the edit turns a stage-panel box to ✅ and no `run/OUTCOME.md` exists in the matching stage folder.
- Fires when a pre-registered milestone line is removed or its text changed (Edit: `old_string` against `new_string`; Write: the last snapshot against the file). Closing a line with text appended does not fire; a line whose text no longer starts any milestone line does.
- Message text: `milestones_hook` in `hooks/project_dev_hooks.py`.
- It does not undo anything. It reports once.

## Hook 3 (optional): panel spawn reminder

- Event: PreToolUse, matcher `Agent`.
- Fires when the spawn prompt names a characterizer, composer or seat: "project-dev: panel seats run headless through judge-composition's seat_run.py; an in-session subagent inherits instruction files."
- Advisory only, like the others.

## What is deliberately left out

- No hook on Edit or Write of code. A gate per edit is what the design rules forbid.
- No hook that re-runs a panel or checks a panel's quality.
- No Stop hook nagging at the end of a turn.

## Relation to other hooks

- These hooks add reminders only. They leave any existing permission or isolation hooks unchanged.

## Tests before install

- Pipe test for each state of Hook 1: a matching command with an artifact, a probe without one, and a non-matching command; expect the right message, then silence on a repeat in the same session.
- Pipe test that every output parses as JSON and none contains `permissionDecision`.
- Fail-open test: missing config, malformed config, missing milestones file; expect exit 0 and no output.
- Pipe test for Hook 2 on a box flip with and without an OUTCOME.md, on a removed milestone line, on a replaced milestone line, and on a box closed with evidence appended (no removal message).
- Live test in a fresh session: a result-bearing smoke run goes through with the reminder visible and no prompt or block added.
