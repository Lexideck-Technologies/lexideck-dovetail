"""Run one judge seat headless through the bundled Claude Code CLI, under the user's own Claude sign-in.

  seat_run.py --cwd SEAT_DIR --system SYSTEM.md --prompt PROMPT.md --out OUT_DIR
              [--model claude-sonnet-5-5] [--mode read|compute] [--allow "python check.py" ...]
              [--add-dir DIR ...] [--project-root DIR ...] [--timeout 1800] [--exe PATH]

What the seat gets:
  - only its system prompt and its prompt: no settings sources, no MCP servers, no slash commands,
    no skills tool, no session persistence;
  - --restricted: file tools confined to SEAT_DIR (and any --add-dir), code-running tools removed
    unless named; --permission-prompts none, so anything needing approval is denied, not left hanging;
  - mode read: Read, Grep, Glob. Mode compute: Read, Grep, Glob, Bash, with only the exact --allow
    commands pre-approved. Give compute seats exact commands or scripts they cannot write: a broad
    rule such as "python *" lets a script open any path.

What the seat cannot avoid (disclose it): the CLI's own environment and account context blocks.

Refuses to start if SEAT_DIR or any ancestor holds AGENTS.md or CLAUDE.md (instruction auto-discovery),
or if SEAT_DIR sits inside any --project-root (the tree whose work is under review; seats run in a
masked working copy outside it). Exits 2 if the tools the CLI reports at start differ from
the tools requested.

Writes to OUT_DIR: system.txt and prompt.txt (exact bytes), result.md (the seat's final text, which
holds its verdicts), tool_log.jsonl (every tool call, its input, and whether it was denied), run.json
(model, cwd, tools at start, denials, paths touched outside SEAT_DIR, usage, duration), stderr.txt.
run.json's outside_paths is the access check: it should be empty.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

KEEP_ENV = ["PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT", "TEMP", "TMP", "COMSPEC",
            "HOMEDRIVE", "HOMEPATH", "SystemDrive", "windir", "PATHEXT"]  # Windows system variables; tested
TOOLS = {"read": ["Glob", "Grep", "Read"], "compute": ["Bash", "Glob", "Grep", "Read"]}
INSTRUCTION_FILES = ("AGENTS.md", "CLAUDE.md")


def instruction_files_above(d: Path) -> list[Path]:
    hits = []
    for p in [d, *d.parents]:
        hits += [p / n for n in INSTRUCTION_FILES if (p / n).exists()]
    return hits


def build_cmd(exe, model, system, prompt, mode, allow, add_dirs):
    cmd = [exe, "-p", "--model", model, "--system-prompt", system, "--setting-sources", "",
           "--strict-mcp-config", "--disable-slash-commands", "--restricted", "--permission-prompts", "none",
           "--no-session-persistence", "--output-format", "stream-json", "--verbose",
           "--tools", ",".join(TOOLS[mode])]
    for d in add_dirs:
        cmd += ["--add-dir", str(d)]
    if allow:
        cmd += ["--allowedTools", *[f"Bash({a})" for a in allow]]
    return cmd + ["--", prompt]  # the tool flags are variadic: the prompt goes after --


def paths_in(inp: dict) -> list[str]:
    out = [v for k, v in inp.items() if k in ("file_path", "path", "notebook_path") and isinstance(v, str)]
    if isinstance(inp.get("command"), str):
        # a path starts at a token boundary: a drive, a parent step, or a root slash followed by a name
        out += re.findall(r"(?:(?<![\w.])[A-Za-z]:[\\/]|(?<![\w.])\.\.[\\/]|(?<![\w.)\]/])/(?=[A-Za-z_~.]))[^\s\"';|&>)]+",
                          inp["command"])
    return out


def outside(p: str, roots: list[Path], cwd: Path) -> bool:
    try:
        q = (cwd / p).resolve() if not os.path.isabs(p) else Path(p).resolve()
    except (OSError, ValueError):
        return True
    return not any(q == r or r in q.parents for r in roots)


def main(a):
    exe = a.exe or os.environ.get("CLAUDE_CODE_EXECPATH")
    assert exe and Path(exe).exists(), "set --exe or CLAUDE_CODE_EXECPATH to the bundled claude.exe"
    cwd = Path(a.cwd).resolve()
    assert cwd.is_dir(), f"no seat folder {cwd}"
    for root in a.project_root:
        assert Path(root).resolve() not in [cwd, *cwd.parents], (
            f"seat folder {cwd} is inside project root {root}; use a working copy outside it")
    hits = instruction_files_above(cwd)
    assert not hits, f"instruction files would be auto-discovered: {hits}"
    if a.allow:
        assert a.mode == "compute", "--allow needs --mode compute"
    system = Path(a.system).read_text(encoding="utf-8")
    prompt = Path(a.prompt).read_text(encoding="utf-8")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "system.txt").write_text(system, encoding="utf-8")
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")

    env = {k: os.environ[k] for k in KEEP_ENV if k in os.environ}
    cmd = build_cmd(exe, a.model, system, prompt, a.mode, a.allow, a.add_dir)
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                           text=True, encoding="utf-8", timeout=a.timeout)
        stdout, stderr, timed_out = r.stdout, r.stderr, False
    except subprocess.TimeoutExpired as e:
        stdout = e.stdout.decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        stderr, timed_out = f"timeout after {a.timeout} s", True

    init, result, uses, denied_ids = {}, {}, {}, set()
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            init = ev
        elif ev.get("type") == "assistant":
            for blk in ev.get("message", {}).get("content", []):
                if blk.get("type") == "tool_use":
                    uses[blk["id"]] = {"tool": blk["name"], "input": blk.get("input", {})}
        elif ev.get("type") == "result":
            result = ev
    for d in result.get("permission_denials", []):
        denied_ids.add(d.get("tool_use_id"))
    roots = [cwd] + [Path(d).resolve() for d in a.add_dir]
    log, outside_paths = [], []
    for tid, u in uses.items():
        rec = {"id": tid, **u, "denied": tid in denied_ids}
        rec["outside"] = [p for p in paths_in(u["input"]) if outside(p, roots, cwd)]
        if rec["outside"] and not rec["denied"]:
            outside_paths += rec["outside"]
        log.append(rec)
    (out / "tool_log.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in log), encoding="utf-8")
    (out / "result.md").write_text(result.get("result") or "", encoding="utf-8")
    (out / "stderr.txt").write_text(stderr or "", encoding="utf-8")
    tools_at_start = sorted(init.get("tools") or [])
    run = {"model": a.model, "mode": a.mode, "cwd": str(cwd), "add_dirs": [str(r) for r in roots[1:]],
           "allow": a.allow, "tools_requested": TOOLS[a.mode], "tools_at_start": tools_at_start,
           "tool_calls": len(log), "denials": len(denied_ids), "outside_paths": outside_paths,
           "ok": bool(result) and not result.get("is_error") and not timed_out, "timed_out": timed_out,
           "stop_reason": result.get("stop_reason"), "usage": result.get("usage"),
           "duration_s": round(time.time() - t0, 1), "exe": exe}
    (out / "run.json").write_text(json.dumps(run, indent=1), encoding="utf-8")
    print(json.dumps({k: run[k] for k in ("ok", "tools_at_start", "tool_calls", "denials", "outside_paths", "duration_s")}))
    if tools_at_start and tools_at_start != TOOLS[a.mode]:
        sys.exit(2)
    sys.exit(0 if run["ok"] and not outside_paths else 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cwd", required=True)
    ap.add_argument("--system", required=True)
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--mode", choices=["read", "compute"], default="read")
    ap.add_argument("--allow", action="append", default=[])
    ap.add_argument("--add-dir", action="append", default=[])
    ap.add_argument("--project-root", action="append", default=[],
                    help="refuse a seat folder inside this tree (repeatable)")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--exe")
    main(ap.parse_args())
