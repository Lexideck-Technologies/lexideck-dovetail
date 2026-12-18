"""Reminder hooks for the project-dev skill. Design: docs/project-dev/hooks-design.md.

  project_dev_hooks.py run          PreToolUse, Bash|PowerShell
  project_dev_hooks.py milestones   PostToolUse, Write|Edit

Acts only when a project-dev.json is found at or above the working folder (run) or
the edited file (milestones). Output is additionalContext only: no hook here denies
a tool call or sets a permission decision. Every error path exits 0 with no output.

project-dev.json, beside the project docs:
  {
    "milestones": "MILESTONES.md",                 relative to this file
    "runs_root": ".",                              where the stage folders live
    "result_run_patterns": ["python .*bench.*\\.py"],
    "stages": {"map": "...", "docs": "...", "code": "...", "results": "..."},
    "stage_folders": {"map": "map-panel", "docs": "doc-audit",
                      "code": "code-audit", "results": "results-audit"}
  }
Each "stages" value is the exact start of that stage's panel line in MILESTONES.md
(after the box). The box on that line gives the state: open (⬜) or closed (✅).
"""
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

CONFIG = "project-dev.json"
BOXES = ("⬜", "✅", "➖")
DEFAULT_FOLDERS = {"map": "map-panel", "docs": "doc-audit", "code": "code-audit", "results": "results-audit"}
STAGE_NAMES = {"map": "map", "docs": "doc", "code": "code", "results": "results"}
ARTIFACT_RE = re.compile(r"--out\b|(?<![0-9&])>>?\s*(?!&|/dev/null|\$null)\S|\|\s*tee\b|Out-File|Set-Content|Tee-Object")


def find_config(start):
    p = Path(start).resolve()
    for d in [p, *p.parents]:
        c = d / CONFIG
        if c.is_file():
            return c
    return None


def load(cfg_path):
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    base = cfg_path.parent
    cfg["_base"] = base
    cfg["_milestones"] = (base / cfg.get("milestones", "MILESTONES.md")).resolve()
    cfg["_runs_root"] = (base / cfg.get("runs_root", ".")).resolve()
    cfg["_project"] = cfg.get("name") or base.name
    return cfg


def stage_states(cfg):
    """Return {stage: 'open' | 'closed' | None} from the boxes on the named lines."""
    text = cfg["_milestones"].read_text(encoding="utf-8")
    states = {}
    for stage, start in (cfg.get("stages") or {}).items():
        states[stage] = None
        for line in text.splitlines():
            body = line.lstrip(" -*")
            for box in BOXES:
                if body.startswith(box) and body[len(box):].strip().startswith(start):
                    states[stage] = "closed" if box == "✅" else "open"
    return states


def once(session, key):
    """True the first time a key is seen in this session."""
    tag = hashlib.sha256(f"{session}|{key}".encode()).hexdigest()[:24]
    mark = Path(tempfile.gettempdir()) / "lexideck-dovetail-project-dev" / tag
    if mark.exists():
        return False
    mark.parent.mkdir(parents=True, exist_ok=True)
    mark.write_text("", encoding="utf-8")
    return True


def say(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def prereg_found(cfg):
    folder = cfg["_runs_root"] / (cfg.get("stage_folders") or DEFAULT_FOLDERS).get("results", "results-audit")
    roots = [folder, cfg["_runs_root"], cfg["_base"]]
    return any(any(r.glob("PREREG*.md")) for r in roots if r.is_dir())


def run_hook(data):
    cmd = (data.get("tool_input") or {}).get("command") or ""
    cfg_path = find_config(data.get("cwd") or os.getcwd())
    if not cfg_path:
        return
    cfg = load(cfg_path)
    pats = cfg.get("result_run_patterns") or []
    if not any(re.search(p, cmd) for p in pats) or not ARTIFACT_RE.search(cmd):
        return
    st = stage_states(cfg)
    name = cfg["_project"]
    if st.get("code") == "open":
        state, msg = "code-open", (f"project-dev, {name}: the code panel (stage 3) is open. Run this. Its numbers "
                                   "are smoke output until the code panel closes; do not enter them in a record.")
    elif st.get("results") == "open" and not prereg_found(cfg):
        state, msg = "no-prereg", (f"project-dev, {name}: no stage 4 pre-registration found. Run this as a probe if "
                                   "you like; write the pre-registration before result-bearing runs.")
    elif st.get("results") == "open":
        state, msg = "results-open", (f"project-dev, {name}: this run leaves results. Before its numbers enter a "
                                      "record, README, manuscript or handoff, the results panel (stage 4) audits them.")
    else:
        return
    if once(data.get("session_id", ""), f"run|{cfg_path}|{state}"):
        say("PreToolUse", msg)


def box_lines(text):
    out = {}
    for line in text.splitlines():
        body = line.lstrip(" -*")
        for box in BOXES:
            if body.startswith(box):
                out[body[len(box):].strip()] = box
    return out


def snapshot_path(milestones):
    tag = hashlib.sha256(str(milestones).encode()).hexdigest()[:24]
    return Path(tempfile.gettempdir()) / "lexideck-dovetail-project-dev" / f"snap-{tag}.md"


def milestones_hook(data):
    inp = data.get("tool_input") or {}
    fp = inp.get("file_path")
    if not fp:
        return
    fp = Path(fp).resolve()
    cfg_path = find_config(fp.parent)
    if not cfg_path:
        return
    cfg = load(cfg_path)
    if fp != cfg["_milestones"] or not fp.is_file():
        return
    now = fp.read_text(encoding="utf-8")
    snap = snapshot_path(fp)
    if data.get("tool_name") == "Edit":
        before = inp.get("old_string") or ""
        after = inp.get("new_string") or ""
    elif snap.is_file():
        before, after = snap.read_text(encoding="utf-8"), now
    else:
        before = after = now
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text(now, encoding="utf-8")
    old, new = box_lines(before), box_lines(after)
    notes = []
    folders = cfg.get("stage_folders") or DEFAULT_FOLDERS
    for stage, start in (cfg.get("stages") or {}).items():
        flipped = [t for t, b in new.items() if b == "✅" and t.startswith(start) and old.get(t) != "✅"]
        if flipped:
            folder = folders.get(stage, DEFAULT_FOLDERS.get(stage, stage))
            if not (cfg["_runs_root"] / folder / "run" / "OUTCOME.md").is_file():
                notes.append(f"project-dev: the {STAGE_NAMES.get(stage, stage)} panel box is checked, but no OUTCOME.md "
                             f"is in {folder}/run/. Add the evidence path, or undo the check.")
    # A line closed with evidence appended keeps its old text as a prefix; any other change to its text is a removal.
    gone = [t for t in old if not any(n.startswith(t) for n in new)]
    still = box_lines(now)
    if gone and any(not any(n.startswith(t) for n in still) for t in gone):
        notes.append("project-dev: a pre-registered milestone line was removed. Mark it dropped (➖) with the date "
                     "and the reason instead, per project-docs.")
    for n in notes:
        if once(data.get("session_id", ""), f"ms|{fp}|{n}"):
            say("PostToolUse", n)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    data = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    if mode == "run" and data.get("tool_name") in ("Bash", "PowerShell"):
        run_hook(data)
    elif mode == "milestones" and data.get("tool_name") in ("Write", "Edit"):
        milestones_hook(data)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
