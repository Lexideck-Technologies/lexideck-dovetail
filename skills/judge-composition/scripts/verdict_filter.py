"""Model-free filter over a seat's verdicts: a drawback stands only if it is paid for and material.

  verdict_filter.py VERDICTS.md [--pool DIR] [--out FILTERED.md]
  verdict_filter.py --selftest

Reads items in the Step 5 schema (one "field: value" per line; a block starts at "item:"). A drawback
is demoted to verdict "note", with filter_reason, when any of these holds:
  unpaid      evidence is missing, or is in neither paid form:
                quote "<span>" at <address>
                command `<cmd>` -> `<output>`
  unfound     (only with --pool) a quoted span does not occur verbatim, whitespace-normalised, in any
              text file under the pool (every quote is checked; a potential defect quotes two spans)
  immaterial  changes is missing or "none" (paid forms are: result, decided item, number, published text)
Clean and abstain verdicts pass unchanged. The input file is never modified. Writes FILTERED.md
(default: VERDICTS.filtered.md) and prints a JSON summary: kept, demoted by reason, passed through.
A drawback with "potential: <reading>" is a potential defect: it is filtered like any drawback and, if kept,
goes to the builder with its reconciling reading.
A command's output is not rerun here; the audit seat or the builder reruns the ones that matter.
"""
import argparse
import json
import re
import sys
from pathlib import Path

QUOTES = re.compile(r'quote\s+(["“`])(?P<span>.{3,}?)\1\s+at\s+\S+', re.S)
QUOTE = re.compile(r'^quote\s+(["“`])(?P<span>.{3,}?)\1\s+at\s+\S+', re.S)
COMMAND = re.compile(r"^command\s+`[^`]+`\s*(->|→)\s*`[^`]*`", re.S)
MATERIAL = {"result", "decided item", "number", "published text"}


def parse(text: str) -> list[dict]:
    items, cur, last = [], None, None
    for line in text.splitlines():
        m = re.match(r"^\s*-?\s*([A-Za-z_]+)\s*:\s*(.*)$", line)
        if m and m.group(1) == "item":
            cur = {"item": m.group(2).strip()}
            items.append(cur)
            last = "item"
        elif cur is not None and m and m.group(1) in ("verdict", "drawbackClass", "abstainReason", "evidence",
                                                        "changes", "rationale", "defectCount", "potential"):
            cur[m.group(1)] = m.group(2).strip()
            last = m.group(1)
        elif cur is not None and last and line.strip() and not line.startswith("```"):
            cur[last] += " " + line.strip()
    return items


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def pool_text(pool: Path) -> str:
    parts = []
    for f in pool.rglob("*"):
        if f.is_file():
            try:
                parts.append(f.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, OSError):
                continue
    return norm("\n".join(parts))


def judge_item(it: dict, pool: str | None) -> str | None:
    """Return the filter reason for a drawback that does not stand, else None."""
    ev = (it.get("evidence") or "").strip()
    if ev.lower() in ("", "null", "none"):
        return "unpaid"
    q, c = QUOTE.match(ev), COMMAND.match(ev)
    if not (q or c):
        return "unpaid"
    if q and pool is not None and any(norm(m.group("span")) not in pool for m in QUOTES.finditer(ev)):
        return "unfound"
    if (it.get("changes") or "").strip().lower() not in MATERIAL:
        return "immaterial"
    return None


def filter_items(items, pool):
    summary = {"kept": 0, "demoted": {"unpaid": 0, "unfound": 0, "immaterial": 0}, "passed": 0}
    for it in items:
        if it.get("verdict", "").strip().lower() != "drawback":
            summary["passed"] += 1
            continue
        why = judge_item(it, pool)
        if why:
            it["verdict"], it["filter_reason"] = "note", why
            summary["demoted"][why] += 1
        else:
            summary["kept"] += 1
    return summary


def render(items) -> str:
    keys = ["item", "verdict", "filter_reason", "drawbackClass", "abstainReason", "evidence", "changes", "potential", "defectCount", "rationale"]
    return "\n\n".join("\n".join(f"{k}: {it[k]}" for k in keys if k in it) for it in items) + "\n"


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "src.md").write_text("Line one says the merge keeps\nthe resident's name.\n", encoding="utf-8")
        pool = pool_text(Path(d))
    cases = [
        ("paid quote, material", 'quote "the merge keeps the resident\'s name" at src.md:1', "result", None),
        ("paid command, material", "command `python check.py` -> `3 != 4`", "number", None),
        ("no evidence", "", "result", "unpaid"),
        ("prose evidence", "the text seems to imply otherwise", "result", "unpaid"),
        ("quote with no address", 'quote "the merge keeps"', "result", "unpaid"),
        ("quote not in pool", 'quote "the merge drops the name" at src.md:1', "result", "unfound"),
        ("two quotes, both in pool", 'quote "the merge keeps" at src.md:1; quote "Line one says" at src.md:1', "result", None),
        ("two quotes, second not in pool", 'quote "the merge keeps" at src.md:1; quote "the name is dropped" at src.md:2', "result", "unfound"),
        ("paid but changes none", "command `python check.py` -> `ok`", "none", "immaterial"),
        ("paid, changes missing", 'quote "the merge keeps" at src.md:1', "", "immaterial"),
    ]
    fails = 0
    for name, ev, ch, want in cases:
        got = judge_item({"verdict": "drawback", "evidence": ev, "changes": ch}, pool)
        ok = got == want
        fails += not ok
        print(("PASS" if ok else "FAIL"), name, "->", got)
    text = "item: K1\nverdict: clean\nrationale: fine\n\nitem: K2\nverdict: drawback\ndrawbackClass: X\nevidence: none\nchanges: result\nrationale: a doubt\n  that wraps\npotential: a campaign look\n"
    items = parse(text)
    s = filter_items(items, None)
    ok = s == {"kept": 0, "demoted": {"unpaid": 1, "unfound": 0, "immaterial": 0}, "passed": 1} and items[1]["rationale"] == "a doubt that wraps" and items[1]["potential"] == "a campaign look"
    fails += not ok
    print(("PASS" if ok else "FAIL"), "parse and summary", s)
    print("selftest failures:", fails)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("verdicts", nargs="?")
    ap.add_argument("--pool")
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    src = Path(a.verdicts)
    items = parse(src.read_text(encoding="utf-8"))
    summary = filter_items(items, pool_text(Path(a.pool)) if a.pool else None)
    out = Path(a.out) if a.out else src.with_suffix(".filtered.md")
    out.write_text(render(items), encoding="utf-8")
    summary["out"] = str(out)
    print(json.dumps(summary))
