"""Model-free filter over a seat's verdicts: a drawback stands only if it is paid for and material.

  verdict_filter.py VERDICTS.md [--pool PATH] [--alias NAME=FILE ...] [--out FILTERED.md] [--strict-address]
                     [--require-rests-on]
  verdict_filter.py --selftest

The pool is a folder or one file. Text files not in UTF-8 are read as Windows-1252; binary files are skipped.
Reads items in the Step 5 schema (one "field: value" per line; a block starts at "item:"). A drawback
is demoted to verdict "note", with filter_reason and a filter_note saying why, when any of these holds:
  unpaid      evidence is missing, or is in neither paid form:
                quote "<span>" at <address>
                command `<cmd>` -> `<output>`, optionally with a note of its inputs in parentheses before the arrow
              or a quoted span is empty, or a line range runs backwards (checked with or without --pool).
              A counter-case follows a quote of the spans it keeps true: quote "<span>" at <address>; case `<fills>` ->
              `<the conclusion, now false>`. Text inside a case is never read as a citation; evidence that begins
              with a case is unpaid.
  unfound     (only with --pool) a quoted span occurs in no file of the pool
  misplaced   (only with --pool) a quoted span is in the pool, but not at the place its address names, or its
              address names a file that is not in the pool; the note says where the span is
  unlocated   (only with --pool and --strict-address) an address names no place the filter can find
  immaterial  changes is missing or "none" (paid forms are: result, decided item, number, published text)

With --pool, every quote is looked up at its address. An address names a place in one of these forms:
  file                      notes.md, or a path ending in a pool file; an exact path wins over a shorter one
  file and lines            notes.md:12, notes.md:12-14, notes.md#L12-L14, notes.md:L12, notes.md L12, notes.md line 12,
                            notes.md: line 12, notes.md lines 12-14 (or 12 to 14, 12 through 14), notes.md (line 12),
                            line 12 of notes.md, line 12 (notes.md), and lists: notes.md:12,15, notes.md L12 and L15,
                            notes.md lines 2, 4, and 6
  record label              a label that begins a line in the pool: Run 42, Test A, [12.3], [0012], === [12.3] ===
  heading                   ## Results (that level only), a setext heading, a bold line standing alone, notes.md#results,
                            section 3; a heading inside a code fence is not a heading
  label range               [12]-[14]
  label in a file           notes.md Run 42, notes.md, Run 42, notes.md (Run 42), Run 42, notes.md, Run 42 in notes.md,
                            a name before a marker (paper_III [12]), or a hint in parentheses: [12] (paper_III)
  label under a heading     ### Results (Experiment 2)
  paragraph number          ¶3, paragraph 3, ¶3-5, paragraphs 2 and 4, paragraph 2 of notes.md, notes.md ¶2
  short names               a file's name without its extension (SPEC:25 for SPEC.md line 25), or a name given
                            with --alias NAME=FILE
The place a label names is the record it begins. A heading runs to the next heading of the same or a higher
level; a numbered section keeps its numbered subsections (section 3 holds 3.1). A setext heading is a single line
after a blank line, a rule or the start of the file, in a file that is not code; in a code or config file a "#"
line is a comment, not a heading. Another label runs to the next line that begins a label of the same shape (Run 43 after Run 42, Test B
after Test A, [13] after [12]); one with text after it on its own line also ends at a blank line, except that a
caption keeps the table under it. A label never names a longer one: Run 4 is not Run 42, def merge is not
def merge_names.
A span counts as found at the place if any occurrence touches it; a span with "...", "…" or "[...]" must lie
inside it ("(...)" counts too). Spans compare with whitespace collapsed, and match whole words: "able to" is not
found in "unable to", "deterministic" not in "non-deterministic", and "0" not in "0.81".
The pieces of an elided span match in order with any text between. Every quote in one of these forms is checked: one
written quote "..." at <address>; two quotes run together ('quote "A" and "B" at X', 'quote "A" (Run 41) against
"B" at Run 42'); one whose address comes just before it ("at [18]: quote ..."); a quote after a joining word
('..., against "B" at Y', also with "in" or backticks); and a bare "..." at <address> with the same address shape
as a quote beside it. A quote holding quotes is read at its longest reading found in the pool; escaped quote marks
(\\") inside a quote are undone when the span is not found as written; quotes inside a command or its output are
not citations. A quoted span in other prose ('which contradicts "B" at Y') is not checked.
The filter demotes a quote as misplaced only when it is sure. It is sure for a file, file and lines, a marker, a
numbered record label or a lettered one (Run 42, Test A) that begins one line of its file, a heading named by its
whole text, a heading slug that names one heading, and a paragraph number, which is judged against all its
readings at once: the marker [N], the Nth run of non-blank lines, the Nth not counting headings, the clause
numbered N, and line N. A span at the first reading found stands; at any other it stands with a note naming the
reading. A lettered label keeps its case: Test A is not "test a smaller batch".
Every other place is read loosely, and a span outside it keeps the drawback with a filter_note saying the location
was not checked and where the span occurs: a label that begins more than one line in a file, a heading named
without its section number or by its first words ("## Terms" for "## 3. Terms and Conditions", used only when no
heading has the cited text), a section number, a qualifier the filter did not read, a name before a marker that matched part
of a file name or no file at all (also as a paragraph number's hint), and a span past a blank line in its record but
before the next record or heading. When an address names no place the filter can find, or names a file not in the
pool alongside words it cannot place, the quote is not judged on location either. A span found where a label begins
more than one line of a file, or where a name, hint or qualifier was not read exactly, stands with a filter_note
saying the location is not certain; one found at a section number or a heading named without its number or by its
first words stands with no note.
--strict-address demotes the unplaced ones as unlocated instead.

Clean and abstain verdicts keep their verdict; a clean verdict's rests_on is checked and noted. The input file is
never modified. Writes FILTERED.md (default: VERDICTS.filtered.md) and prints a JSON summary: kept, demoted by
reason, passed through, the number of quotes located and not checked, and the rests_on counts.

rests_on names the one premise a clean or drawback verdict falls without: "<premise> <- <source>", where the source
is a quote with its address or a command with its output; joint premises are separated by ";", and a premise that is
a span word for word is given as the quote alone. The premise sentence is not checked, only that its source is where
it says, by the rules above.
  drawback    a rests_on that names no source (unpaid), or whose source is unpaid, unfound, misplaced (or unlocated
              under --strict-address), demotes the drawback with that reason; its filter_note begins "rests_on: ".
              "default" names no source on a drawback.
  clean       the verdict stands; a failing source adds a filter_note and counts toward rests_on_failed.
              "default" (a clean given by a seat's invariant default, such as J4's "when unsure, clean") is counted
              under rests_on_default and not checked.
  missing     a clean or drawback with no rests_on, or "null", gets the filter_note "no rests_on" and counts toward
              rests_on_missing; with --require-rests-on such a drawback is demoted unpaid.
  abstain     rests_on is not read.
rests_on_checked counts the fields whose source was checked, rests_on_failed included.
A drawback with "potential: <reading>" is a potential defect: it is filtered like any drawback and, if kept,
goes to the builder with its reconciling reading.
A command's output is not rerun here; the audit seat or the builder reruns the ones that matter.
"""
import argparse
import bisect
import json
import re
import sys
from pathlib import Path

# A quote: straight, curly or backtick marks, then "at", then the address (parsed separately).
QUOTE_AT = re.compile(r'quote\s+(?:"(?P<a>.+?)"|“(?P<b>.+?)”|`(?P<c>.+?)`)\s+at\s+', re.S)
QUOTE_START = re.compile(r'^quote\s+(?:"(.+?)"|“(.+?)”|`(.+?)`)\s+at\s+\S', re.S)
QUOTE_ANY = re.compile(r'\bquote\s+(?:"(?P<a>.+?)"|“(?P<b>.+?)”|`(?P<c>.+?)`)', re.S)
INPUTS = r"(?:\((?:[^()]|\([^()]*\))*\)\s*)?"  # an optional note of the inputs between a command and its arrow
COMMAND = re.compile(r"^command\s+`[^`]+`\s*" + INPUTS + r"(->|→)\s*`[^`]*`", re.S)
MATERIAL = {"result", "decided item", "number", "published text"}
REASONS = ("unpaid", "unfound", "misplaced", "unlocated", "immaterial")
# a counter-case: its fills and conclusion are not citations
CASE_ANY = re.compile(r"\bcase\s+`[^`]*`\s*(?:->|→)\s*`[^`]*`")
COMMAND_IN = re.compile(r"\bcommand\s+`[^`]+`\s*" + INPUTS + r"(->|→)\s*`[^`]*`", re.S)
# a premise sentence and its arrow, before the source it is read from
PREMISE = re.compile(r"(^|;)\s*[^;\"“”`]*?(?:<-|←)\s*")

MARKUP = " \t#>*-+|="
DASH = r"(?:[-–—]|to|through|thru)"
FILE = r"[^\s;,()\"“”`]+?\.[A-Za-z0-9]{1,8}"
FENCED = re.compile(r"===\s*(\[[^\]\n]+\])\s*===")
BRACKETS = re.compile(r"(\[[^\]\n]+\])(?:\s*[-–—]\s*(\[[^\]\n]+\]))?")
PATH = re.compile(rf"(?P<path>{FILE})(?=$|[\s:;,#)])"
                  rf"(?:(?::L?|#L)(?P<a>\d+)(?:\s*{DASH}\s*L?(?P<b>\d+))?"
                  rf"|[:,]?\s+(?:lines?\s+|L)(?P<c>\d+)(?:\s*{DASH}\s*L?(?P<d>\d+))?)?")
MORE_LINES = re.compile(rf"\s*(?:,\s*and|,|and|&)\s*(?:lines?\s+|L|:)?(?P<a>\d+)(?:\s*{DASH}\s*L?(?P<b>\d+))?(?![\w.])")
LINE_OF = re.compile(rf"^lines?\s+(?P<a>\d+)(?:\s*{DASH}\s*(?P<b>\d+))?\s+(?:of|in)\s+(?P<path>{FILE})(?=$|[\s;,)])")
STEM_LINE = re.compile(r"^(?P<stem>[A-Za-z][\w-]{1,40}):(?P<a>\d+)(?:\s*[-–—]\s*(?P<b>\d+))?(?=$|[\s;,)])")
NAME_MARKER = re.compile(r"^(?P<name>[A-Za-z][\w.-]{0,40})\s+(?=\[|===)")
PARA = re.compile(rf"^(?:¶¶?\s*|paragraphs?\s+|paras?\.?\s+)(?P<a>\d+)(?:\s*{DASH}\s*(?:¶\s*)?(?P<b>\d+))?(?![\d.])", re.I)
MORE_PARA = re.compile(rf"\s*(?:,\s*and|,|and|&)\s*(?:¶\s*)?(?P<a>\d+)(?:\s*{DASH}\s*(?P<b>\d+))?(?![\w.])")
LABEL_END = re.compile(r"\s*(?:;|,\s|\s\(|\.\s(?![\dIVXivx(])|\.$|\s(?:vs\.?|against|and|versus|where|which|reads|says)\s|$)")
HINT = re.compile(r"^\s*\(([^)]{1,80})\)")
FILE_TAIL = re.compile(rf"^\s*(?:,|\s(?:in|of))\s*(?P<f>{FILE})(?=$|[\s;,.)])")
# where an address stops and the evidence goes on: a semicolon, another quote, a joining word, or a sentence end
CLAUSE_END = re.compile(r"\s*(?:;|[\"“”`]|\s(?:quote|vs\.?|versus|against|compared|whereas|while|but)\b|\.\s|\.$)")
# a joining word right before a bare quote: 'quote "A" at X, against "B" at Y'
CONNECT = re.compile(r"(?:;|,|\b(?:and|or|vs\.?|versus|against|compared(?:\s+(?:with|to))?|compare|while|whereas|but|with))"
                     r"(?:\s+[A-Za-z]+){0,2}\s*,?\s*$", re.I)
# two quotes run together inside one span: 'quote "A" and "B" at X', 'quote "A" (Run 41) against "B" at Run 42'
SPLIT = re.compile(r'"\s*(?:\((?P<addr>[^()"]{1,60})\))?\s*[,;]?\s*(?:(?:and|or|vs\.?|versus|against|compared\s+(?:with|to)|'
                   r'then|but|while|whereas)\s*,?\s*)?"')
ELLIPSIS = re.compile(r"[\[(]\s*(?:\.\.\.|…)\s*[\])]|\.{3,}|…")
ADDR_BEFORE = re.compile(r'(?:\bat\s+|^|[;,]\s*)(?P<addr>[^;,:"“”`]{1,60}?)\s*:\s*$')
BARE_AT = re.compile(r'(?:"(?P<a>[^"\n]+?)"|“(?P<b>[^”\n]+?)”|`(?P<c>[^`\n]+?)`)\s+(?P<intro>at|in)\s+')
# a command and its output: quotes inside them are not citations
COMMAND_ANY = re.compile(r"\bcommand\s+`[^`]*`(?:\s*" + INPUTS + r"(?:->|→)\s*`[^`]*`)?")
CLOSE = {'"': '"', "“": "”", "`": "`"}
SEGMENT_END = re.compile(r";\s*(?=(?:quote|command)\s)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*[\w+.#-]*\s*$")
# files whose "#" lines are comments, not headings
CODE_EXT = {"py", "sh", "bash", "ps1", "ini", "cfg", "conf", "toml", "yaml", "yml", "r", "pl", "rb", "mk", "js", "ts",
            "c", "h", "cc", "cpp", "hpp", "java", "go", "rs", "json", "csv", "tsv", "sql", "lua", "jl", "m", "env"}


def parse(text: str) -> list[dict]:
    items, cur, last = [], None, None
    for line in text.splitlines():
        m = re.match(r"^\s*-?\s*([A-Za-z_]+)\s*:\s*(.*)$", line)
        if m and m.group(1) == "item":
            cur = {"item": m.group(2).strip()}
            items.append(cur)
            last = "item"
        elif cur is not None and m and m.group(1) in ("verdict", "drawbackClass", "abstainReason", "evidence",
                                                        "rests_on", "changes", "rationale", "defectCount", "potential"):
            if m.group(1) in ("evidence", "rests_on") and m.group(1) in cur:
                cur[m.group(1)] += "; " + m.group(2).strip()  # a repeated field never erases an earlier citation
            else:
                cur[m.group(1)] = m.group(2).strip()
            last = m.group(1)
        elif cur is not None and last and line.strip() and not line.startswith("```"):
            cur[last] += " " + line.strip()
    return items


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def bounds(piece: str):
    """Word boundaries for a span piece: no quote starts or ends inside a word, a hyphenated word or a number."""
    head = tail = ""
    if piece[0].isdigit():
        head = r"(?<![\w-])(?<!\d[.,])"
    elif piece[0].isalnum():
        head = r"(?<!\w)(?<!\w-)"
    if piece[-1].isdigit():
        tail = r"(?![\w])(?![.,]\d)(?!-\w)"
    elif piece[-1].isalnum():
        tail = r"(?!\w)(?!-\w)"
    return head, tail


class Doc:
    """One pool file: its lines, its whitespace-collapsed text with a map back to line numbers, and its headings."""

    def __init__(self, rel: str, text: str):
        lines = text.split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        self.rel, self.lines = rel, [x[:-1] if x.endswith("\r") else x for x in lines]
        words, starts, wl, pos = [], [], [], 0
        for i, line in enumerate(self.lines, 1):
            for w in line.split():
                words.append(w)
                starts.append(pos)
                wl.append(i)
                pos += len(w) + 1
        self.text, self.starts, self.wordline = " ".join(words), starts, wl
        name = rel.rsplit("/", 1)[-1]
        prose = ("." not in name) or name.rsplit(".", 1)[1].lower() not in CODE_EXT
        infence = [False] * len(self.lines)
        opened = None
        for i, line in enumerate(self.lines):  # only fences that close are fences
            f = FENCE.match(line)
            body = self.lines[i + 1] if i + 1 < len(self.lines) else ""
            if f and opened is None and len(f.group(1)) > 3 and not f.group(0).strip().lstrip(f.group(1)[0]).strip() and \
                    re.match(r"^#{1,6}\s", body):
                continue  # a bare fence line right above a heading is a divider, not code
            if f and opened is None:
                opened = (i, f.group(1)[0])
            elif f and opened and f.group(1)[0] == opened[1] and not f.group(0).strip().lstrip(opened[1]).strip():
                for k in range(opened[0], i + 1):
                    infence[k] = True
                opened = None
        self.levels, self.weak = [0] * len(self.lines), [False] * len(self.lines)
        item = re.compile(r"^\s*(?:[-*+>|]|\d+[.)])\s")
        rule = re.compile(r"^\s*(?:=+|-{3,}|\*{3,}|_{3,}|~{3,})\s*$")
        for i, line in enumerate(self.lines):
            if infence[i] or not prose:
                continue
            nxt = self.lines[i + 1] if i + 1 < len(self.lines) else ""
            m = re.match(r"^(#{1,6})\s", line)
            if m:
                self.levels[i] = len(m.group(1))
            elif line.strip() and not item.match(line) and not rule.match(line) and re.match(r"^\s*(=+|-{2,})\s*$", nxt) and \
                    (i == 0 or re.match(r"^\s*(?:=+|-{3,}|\*{3,}|_{3,}|~{3,})?\s*$", self.lines[i - 1])):
                self.levels[i], self.weak[i] = (1 if nxt.strip()[0] == "=" else 2), True  # setext: underlined
            elif re.fullmatch(r"\s*(\*\*|__)[^*_\n]+?\1\s*:?\s*", line):
                self.levels[i], self.weak[i] = 7, True  # a bold line standing alone works as the lowest heading

    def level(self, i: int) -> int:
        return self.levels[i - 1] if 1 <= i <= len(self.levels) else 0

    def firm(self, i: int) -> int:
        """The level of a # heading at line i, 0 for a setext or bold one or none."""
        return 0 if not (1 <= i <= len(self.levels)) or self.weak[i - 1] else self.levels[i - 1]

    def heading_text(self, i: int) -> str:
        return norm(self.lines[i - 1].strip(MARKUP)).lower().rstrip(":")

    def line_at(self, k: int) -> int:
        return self.wordline[max(0, bisect.bisect_right(self.starts, k) - 1)] if self.wordline else 1

    def occurrences(self, span: str):
        """Yield (first line, last line) of each occurrence of a normalised span; an ellipsis matches any gap."""
        pieces = [p.strip() for p in ELLIPSIS.split(span) if p.strip()]
        if not pieces:
            return
        parts = []
        for p in pieces:
            h, t = bounds(p)
            parts.append(h + re.escape(p) + t)
        pat = re.compile(r".*?".join(parts), re.S)
        i = 0
        while True:
            m = pat.search(self.text, i)
            if not m:
                return
            yield self.line_at(m.start()), self.line_at(m.end() - 1)
            i = m.start() + 1


class Pool:
    def __init__(self, path: Path, aliases: dict | None = None):
        self.aliases = {k.lower(): v for k, v in (aliases or {}).items()}
        files = [path] if path.is_file() else sorted(f for f in path.rglob("*") if f.is_file())
        self.docs = []
        for f in files:
            try:
                data = f.read_bytes()
            except OSError:
                continue
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                if b"\x00" in data[:8192]:
                    continue  # a binary file holds no quotable text
                text = data.decode("cp1252", errors="replace")  # a text file saved in a Windows code page
            rel = f.name if path.is_file() else f.relative_to(path).as_posix()
            self.docs.append(Doc(rel, text))

    @classmethod
    def empty(cls) -> "Pool":
        """A pool with no files: used without --pool to check only the form of each address."""
        pool = cls.__new__(cls)
        pool.aliases, pool.docs = {}, []
        return pool

    @staticmethod
    def clean(p: str) -> str:
        return re.sub(r"^(?:\./)+", "", p.replace("\\", "/").strip("`'\"")).lstrip("/")

    def files(self, p: str):
        p = self.clean(p)
        if not p:
            return []
        if p.lower() in self.aliases:
            p = self.clean(self.aliases[p.lower()])
        low = p.lower()
        exact = [d for d in self.docs if d.rel.lower() == low]
        if exact:
            return exact
        longer = [d for d in self.docs if low.endswith("/" + d.rel.lower())]
        if longer:
            best = max(len(d.rel) for d in longer)
            return [d for d in longer if len(d.rel) == best]
        tail = [d for d in self.docs if d.rel.lower().endswith("/" + low)]
        if tail or "." in low.rsplit("/", 1)[-1]:
            return tail
        key = re.sub(r"[^a-z0-9]+", "_", low).strip("_")
        return [d for d in self.docs if re.sub(r"[^a-z0-9]+", "_", d.rel.lower().rsplit("/", 1)[-1].rsplit(".", 1)[0])
                .strip("_") == key]  # SPEC -> SPEC.md, "paper III" -> paper_III.md

    def hinted(self, hint: str):
        """Files a hint names: (docs, how), how one of exact, partial, missing, none."""
        out, how = [], "none"
        for h in (x.strip() for x in re.split(r"[,;]", hint)):
            if not h:
                continue
            exact = self.files(h)
            if exact:
                out, how = out + exact, "exact"
                continue
            if re.search(r"\.[A-Za-z][A-Za-z0-9]{0,7}$", h):
                how = "missing" if how == "none" else how
                continue
            t = re.sub(r"[^a-z0-9]+", "_", h.lower()).strip("_")
            part = [d for d in self.docs if t and re.search(r"(^|[^a-z0-9])" + re.escape(t) + r"($|[^a-z0-9])",
                                                             re.sub(r"[^a-z0-9]+", "_", d.rel.lower()))]
            if part:
                out, how = out + part, ("exact" if how == "exact" else "partial")
        return out, how


def heading_label(a: str) -> str:
    """A heading address runs to a semicolon, a comma, an opening parenthesis after a space, or the end."""
    return re.split(r"\s*(?:;|,\s|\s\(|\s(?:in|of)\s+\S+\.[A-Za-z]{1,8}\b)", a.strip(), maxsplit=1)[0]


def longest_heading(docs, text: str, level: int = 0):
    """The longest heading text in docs that the address text begins with, as a whole phrase ('' if none)."""
    t = norm(text.strip(MARKUP)).lower()
    best = ""
    for d in docs:
        for i in range(1, len(d.lines) + 1):
            lv = d.level(i)
            if not lv or (level and lv != level):
                continue
            h = d.heading_text(i)
            if h and len(h) > len(best) and t.startswith(h) and (len(t) == len(h) or not t[len(h)].isalnum()):
                best = h
    return best


def begins(s: str, lab: str) -> bool:
    """s begins with the label as a whole: "Run 4" does not begin "Run 42", "Step 3" does not begin "Step 3.1",
    "def merge" does not begin "def merge_names", and a label followed by a comma is a citation, not a label."""
    if not s.startswith(lab):
        return False
    rest = s[len(lab):]
    return not rest or not (rest[0].isalnum() or rest[0] in "_," or (lab[-1].isdigit() and re.match(r"[.\-–]\d", rest)))


def kind_of(label: str):
    """(kind, number or None, shape): "run 42" -> ("run ", (42,), "digit"); "test a" -> ("test ", None, "alpha")."""
    lab = norm(label.lstrip(MARKUP)).lower()
    m = re.match(r"^(\D*?)0*(\d+(?:\.\d+)*)", lab)
    if m:
        return m.group(1), tuple(int(x) for x in m.group(2).split(".")), "digit"
    m = re.match(r"^(.*\s)\S", lab)
    return (m.group(1), None, "alpha") if m else ("", None, None)


def label_anchors(doc: Doc, label: str, part: bool = False):
    """Lines (1-based) where the label begins a line, after leading markup."""
    hashes = re.match(r"^\s*(#{1,6})\s", label)
    lab = norm(label.lstrip(MARKUP)).lower()
    if not lab:
        return []
    sec = re.match(r"^(?:section|sec\.?|§)\s*([\w.]+?)\.?$", lab)
    num = re.fullmatch(r"\[0*(\d+)\]", lab)  # [12] also names a zero-padded [0012]
    bare = lab.strip(MARKUP + ":")
    kind, _, shp = kind_of(label)
    orig = norm(label.lstrip(MARKUP))
    letter = orig[len(kind):] if shp == "alpha" and not hashes and len(orig) - len(kind) <= 3 else ""
    out = []
    for i, line in enumerate(doc.lines, 1):
        s = norm(line.lstrip(MARKUP)).lower()
        lv = doc.level(i)
        if sec:
            if lv and lv < 7 and begins(s, sec.group(1)):
                out.append(i)
            continue
        if hashes and lv != len(hashes.group(1)):
            continue
        if begins(s, lab) or (num and re.match(r"^\[0*" + num.group(1) + r"\](?!,)", s)):
            if lv and len(doc.heading_text(i)) > len(bare) and not re.search(r"[\d\])]$", bare):
                continue  # "## Results" does not name "## Results (rerun)"
            if letter and norm(line.lstrip(MARKUP))[len(kind):len(kind) + len(letter)] != letter:
                continue  # "Test A" is not "test a smaller batch": a lettered label keeps its case
            out.append(i)
    if part:  # asked only when no file has this label: a heading named without its number, or by its first words
        out = []
        if sec or num or not bare:
            return out
        for i in range(1, len(doc.lines) + 1):
            lv = doc.level(i)
            if not lv or (hashes and lv != len(hashes.group(1))):
                continue
            h = doc.heading_text(i)
            if begins(re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", h), bare) or (h != bare and begins(h, bare)):
                out.append(i)
    return out


def record_end(doc: Doc, start: int, label: str, loose: bool = False) -> int:
    """Last line of the record the label at `start` begins.

    Tight reading: a heading runs to the next heading of the same or a higher level (a numbered section keeps its
    numbered subsections). Another label runs to the next heading, to the next line that begins a later label of the
    same shape at the same indent ("Run 43" after "Run 42", "Test B" after "Test A", "[13]" after "[12]"), or, if it
    has text after it on its own line, to a blank line (a caption keeps the table under it).
    Loose reading: blank lines, setext and bold lines do not end a record; it runs to the next later label of the
    same shape or the next # heading.
    """
    first = doc.lines[start - 1]
    level = doc.level(start)
    lab = norm(label.lstrip(MARKUP)).lower()
    kind, num, shape = kind_of(label)
    lead = first[:len(first) - len(first.lstrip(MARKUP))]
    inline = bool(norm(first.lstrip(MARKUP))[len(lab):].strip(MARKUP + ":.,"))
    secnum = re.match(r"^(\d+(?:\.\d+)*)\.?(?:\s|$)", doc.heading_text(start)) if level else None
    table = False
    for j in range(start + 1, len(doc.lines) + 1):
        line = doc.lines[j - 1]
        lv = doc.level(j) if not loose or (level and doc.weak[start - 1]) else doc.firm(j)
        if level:
            if lv and lv <= level and level < 7 and lv < 7 or (level == 7 and lv):
                if secnum and re.match(re.escape(secnum.group(1)) + r"\.\d", doc.heading_text(j)):
                    continue  # "3.1 Name conflicts" belongs to section 3
                return j - 1
            continue
        if lv:
            return j - 1
        if not loose and inline and not line.strip():
            if kind.strip().startswith("tab") and not table and j < len(doc.lines) and \
                    doc.lines[j].lstrip().startswith("|"):
                table = True  # a caption's table belongs to it
                continue
            return j - 1
        if shape and line[:len(line) - len(line.lstrip(MARKUP))] == lead:
            s = norm(line.lstrip(MARKUP)).lower()
            if s.startswith(kind) and not begins(s, lab):
                k2, n2, sh2 = kind_of(s)
                after = s[len(kind):]
                if shape == "digit" and sh2 == "digit" and k2 == kind and n2 > num and \
                        not re.match(r"^0*\d+(?:\]|\b)\s*,", after):
                    return j - 1
                if shape == "alpha" and after[:1].isalpha() and \
                        re.match(r"^\S+\s*(?:[:.)\]-]|$)", after):
                    return j - 1
        if not loose and not shape and not line.strip():
            return j - 1
    return len(doc.lines)


def rec(doc: Doc, start: int, label: str):
    """A label's place: (doc, first line, last line, last line of the loose reading)."""
    return doc, start, record_end(doc, start, label), record_end(doc, start, label, loose=True)


def paragraphs(doc: Doc):
    """(first line, last line) of each paragraph: a run of non-blank lines, counted from 1."""
    out, start = [], None
    for i, line in enumerate(doc.lines + [""], 1):
        if line.strip() and start is None:
            start = i
        elif not line.strip() and start is not None:
            out.append((start, i - 1))
            start = None
    return out


def blocks(doc: Doc):
    """Paragraphs that are not a heading alone."""
    return [(a, b) for a, b in paragraphs(doc) if not all(doc.level(i) for i in range(a, b + 1))]


def numbered(doc: Doc, n: int):
    """The clause that begins "n." or "n)" at the start of a line, to the next later number or heading."""
    out = []
    for i, line in enumerate(doc.lines, 1):
        if re.match(rf"^\s*(?:\*\*)?{n}[.)]\s", line):
            e = len(doc.lines)
            for j in range(i + 1, len(doc.lines) + 1):
                m = re.match(r"^\s*(?:\*\*)?(\d+)[.)]\s", doc.lines[j - 1])
                if doc.firm(j) or (m and int(m.group(1)) > n):
                    e = j - 1
                    break
            out.append((doc, i, e))
    return out


def para_parts(a: str):
    """For a paragraph address: ([(lo, hi)], the rest of the address) or None."""
    m = PARA.match(a)
    if not m:
        return None
    nums = [(int(m.group("a")), int(m.group("b") or m.group("a")))]
    rest = a[m.end():]
    more = MORE_PARA.match(rest)
    while more:
        nums.append((int(more.group("a")), int(more.group("b") or more.group("a"))))
        rest = rest[more.end():]
        more = MORE_PARA.match(rest)
    return nums, rest


def para_readings(pool: Pool, addr: str):
    """Every reading of a paragraph number: (name, [(doc, first line, last line)]), the first reading first."""
    a = addr.strip().strip("`'\"")
    pp = para_parts(a)
    if not pp:
        return []
    nums, rest = pp
    h, ft = HINT.match(rest), FILE_TAIL.match(rest)
    docs = (pool.files(ft.group("f")) if ft else []) or (pool.hinted(h.group(1))[0] if h else []) or \
        ([] if ft else pool.docs)
    out = []
    marks, every, nohead, clause, lines = [], [], [], [], []
    for lo, hi in nums:
        for d in docs:
            marks += [(d, s, record_end(d, t, f"[{hi}]", loose=True) if t else e)
                      for s in label_anchors(d, f"[{lo}]") for t in [([x for x in label_anchors(d, f"[{hi}]")
                                                                        if x >= s] or [0])[0]]
                      for e in [record_end(d, s, f"[{lo}]", loose=True)]]
            for f, acc in ((paragraphs, every), (blocks, nohead)):
                ps = f(d)
                if hi <= len(ps):
                    acc.append((d, ps[lo - 1][0], ps[hi - 1][1]))
            for n in range(lo, hi + 1):
                clause += numbered(d, n)
            lines.append((d, lo, hi))
    label = ", ".join(f"{lo}" + (f"-{hi}" if hi != lo else "") for lo, hi in nums)
    out.append((f"marker [{label}]", marks))
    out.append((f"paragraph {label} counting every block", every))
    out.append((f"paragraph {label} not counting headings", nohead))
    out.append((f"the clause numbered {label}", clause))
    out.append((f"line {label}", lines))
    return [(n, p) for n, p in out if p]


def places(pool: Pool, addr: str):
    """Resolve an address to (description, places, info).

    places: [(doc, first, last, loose last)], [] if it names no place the filter can find, or "reversed" / "missing".
    info: strong (a form whose miss is a sure misplacement), several (a label that begins more than one line in one
    file), why (how a loose form was read).
    """
    info = {"strong": False, "several": False, "why": None}
    a = addr.strip().strip("`'\"")
    m = FENCED.match(a)
    if m:
        a = m.group(1) + a[m.end():]
    m = STEM_LINE.match(a)
    if m and pool.files(m.group("stem")):
        docs = pool.files(m.group("stem"))
        lo = int(m.group("a")); hi = int(m.group("b") or lo)
        if hi < lo:
            return m.group(0), "reversed", info
        info["strong"] = True
        return m.group(0), [(d, lo, hi, hi) for d in docs], info
    m = NAME_MARKER.match(a)
    named = None
    if m and not PATH.match(a):
        named = pool.files(m.group("name"))
        if not named:
            part, how = pool.hinted(m.group("name"))
            if how == "missing":
                return a, [], info  # a file name that is not in the pool: not placed
            named = part or None
            info["why"] = (f'the name "{m.group("name")}" matched part of a file name' if part else
                           f'the name "{m.group("name")}" matched no file, so every file was read')
        a = a[m.end():]
        f = FENCED.match(a)
        if f:
            a = f.group(1) + a[f.end():]
    # "notes.md (line 12)" and "line 2 (runs.txt)" put one half of the address in parentheses
    a = re.sub(rf"^(?P<f>{FILE})\s*\(\s*(?P<l>(?:lines?\s+|L)\d+(?:\s*{DASH}\s*L?\d+)?)\s*\)", r"\g<f> \g<l>", a)
    a = re.sub(rf"^(?P<l>lines?\s+\d+(?:\s*{DASH}\s*\d+)?)\s*\(\s*(?P<f>{FILE})\s*\)", r"\g<l> of \g<f>", a)
    m = LINE_OF.match(a)
    if m:
        a = f"{m.group('path')}:{m.group('a')}" + (f"-{m.group('b')}" if m.group("b") else "") + a[m.end():]
    m = PATH.match(a)
    if m and (m.group("a") or m.group("c")) and m.group("b" if m.group("a") else "d") and \
            int(m.group("b") or m.group("d")) < int(m.group("a") or m.group("c")):
        return m.group(0), "reversed", info
    if m and re.search(r"[A-Za-z]", m.group("path").rsplit(".", 1)[1]) and not pool.files(m.group("path")) and \
            (m.group("a") or m.group("c") or not a[m.end():].strip(" \t,:;.")):
        info["strong"] = True
        return m.group(0), "missing", info
    if m and pool.files(m.group("path")):
        docs = pool.files(m.group("path"))
        lo, hi = m.group("a") or m.group("c"), m.group("b") or m.group("d")
        rest = a[m.end():]
        if lo:
            spans = [(int(lo), max(int(lo), int(hi or lo)))]
            more = MORE_LINES.match(rest)
            while more:  # "a.md:12,15,16", "a.md L44 and L157": the place is every line listed
                spans.append((int(more.group("a")), max(int(more.group("a")), int(more.group("b") or more.group("a")))))
                rest = rest[more.end():]
                more = MORE_LINES.match(rest)
            info["strong"] = True
            desc = m.group(0) + "".join(f", {x}" + (f"-{y}" if y != x else "") for x, y in spans[1:])
            return desc, [(d, x, y, y) for d in docs for x, y in spans], info
        slug = re.match(r"^#(?!L\d)([\w-]+)", rest)
        if slug:  # notes.md#results: the heading whose anchor slug that is
            want = slug.group(1).lower()
            found = [rec(d, i, d.lines[i - 1]) for d in docs for i in range(1, len(d.lines) + 1)
                     if d.level(i) and re.sub(r"[^\w]+", "-", d.heading_text(i)).strip("-") == want]
            info["strong"] = len(found) == 1
            return f"{m.group('path')}#{slug.group(1)}", found, info
        rest = CLAUSE_END.split(rest, maxsplit=1)[0].strip(" \t,:")  # the rest of the evidence is not this address
        wrapped = re.fullmatch(r"\(\s*([^()]+?)\s*\)", rest)
        rest = wrapped.group(1) if wrapped else rest
        if re.search(r"\w", rest):
            if para_parts(rest):  # notes.md ¶3: a paragraph in that file
                return places(pool, f"{rest} of {m.group('path')}")
            # a part of the address the filter cannot place leaves the quote unchecked, never the whole file
            desc, found, info = label_places(pool, rest, docs)
            return f"{m.group('path')} {desc}", found, info
        info["strong"] = True
        return m.group("path"), [(d, 1, max(1, len(d.lines)), max(1, len(d.lines))) for d in docs], info
    pp = para_parts(a)
    if pp:
        nums, rest = pp
        if any(hi < lo for lo, hi in nums):
            return a, "reversed", info
        ft, h = FILE_TAIL.match(rest), HINT.match(rest)
        how = pool.hinted(h.group(1))[1] if h and not ft else "exact"
        if (ft and not pool.files(ft.group("f"))) or how == "missing":
            return a, [], info
        if how in ("none", "partial"):  # a hint that names no file, or part of one: read loosely, and say so
            info["why"] = (f'the hint "{h.group(1)}" matched part of a file name' if how == "partial" else
                           f'the hint "{h.group(1)}" matched no file, so every file was read')
        else:
            info["strong"] = True  # a paragraph number is judged against every reading of it at once
        readings = para_readings(pool, a)
        first = readings[0][1] if readings else []
        return PARA.match(a).group(0) + rest[:0], [(d, x, y, y) for d, x, y in first], info
    return label_places(pool, a, named, info)


def label_places(pool: Pool, a: str, scope=None, info=None):
    """Resolve a record label, a marker or a heading, with any file or heading qualifier after it."""
    info = info or {"strong": False, "several": False, "why": None}
    t = re.match(rf"^(?P<l>[^;,()\"“”`]{{1,60}}?)\s+(?:in|of)\s+(?P<f>{FILE})(?=$|[\s;,.)])", a)
    if t and not PATH.match(a):
        a = f"{t.group('l')}, {t.group('f')}" + a[t.end():]
    clause = CLAUSE_END.split(a, maxsplit=1)[0]
    m = BRACKETS.match(a)
    heading = False
    if m:
        first, last, rest = m.group(1), m.group(2), a[m.end():]
        strong = True
    elif a.startswith("#"):
        lvl = len(re.match(r"^#+", a).group(0))
        whole = longest_heading(scope or pool.docs, clause.lstrip("#"), lvl)
        first = ("#" * lvl + " " + whole) if whole else heading_label(a)
        rest = a[len(a) - len(a.lstrip("#")):].lstrip()[len(whole):] if whole else a[len(first):]
        last, strong, heading = None, bool(whole), True
    else:
        cut = LABEL_END.split(a, maxsplit=1)[0]
        whole = longest_heading(scope or pool.docs, clause)
        if whole and len(whole) > len(norm(cut)):  # "Results and Discussion" is one heading, not "Results"
            first, rest, heading = clause[:len(whole)], a[len(whole):], True
        else:
            first, rest = cut, a[len(cut):]
        last = None
        k, n, shape = kind_of(first)
        strong = bool(shape) and not re.match(r"^(?:section|sec\.?|§|¶|para|paragraph)", first.strip().lower()) \
            and not heading
    first = first.strip()
    if not first:
        return a, [], info
    rest = CLAUSE_END.split(rest, maxsplit=1)[0]
    h, ft = HINT.match(rest), FILE_TAIL.match(rest)
    tail_docs = pool.files(ft.group("f")) if ft else []
    hint_docs, how = pool.hinted(h.group(1)) if h else ([], "none")
    if (ft and not tail_docs) or how == "missing":
        return f"{first} ({(ft or h).group(1 if h and not ft else 'f')})", [], info  # a file not in the pool
    used = (ft or h).end() if (ft or h) else 0
    leftover = rest[used:]
    if re.match(r"^\s*,\s*\w", leftover):
        return f"{first}{leftover.split(';')[0]}", [], info  # a qualifier after a comma the filter cannot place
    docs = scope or tail_docs or (hint_docs if how in ("exact", "partial") else [])
    if how == "partial" and not scope and not tail_docs:
        info["why"] = f'the hint "{h.group(1)}" matched part of a file name'
    found = []
    anchors = {id(d): label_anchors(d, first) for d in docs or pool.docs}
    if not last and not any(anchors.values()):
        anchors = {id(d): label_anchors(d, first, part=True) for d in docs or pool.docs}
    for d in docs or pool.docs:
        for s in anchors[id(d)]:
            if last:
                ends = [record_end(d, t2, last) for t2 in label_anchors(d, last) if t2 >= s]
                e = min(ends) if ends else record_end(d, s, first)
                found.append((d, s, e, e))
            else:
                found.append(rec(d, s, first))
    if h and how == "none":  # a qualifier in parentheses that is not a file: a heading the place sits under
        q = h.group(1).strip()
        outer = [(d, s, record_end(d, s, q)) for d in (docs or pool.docs) for s in label_anchors(d, q) if d.level(s)]
        if outer:
            found = [f for f in found if any(f[0] is d and s < f[1] <= e for d, s, e in outer)]
        elif found:
            info["why"] = f'the qualifier "({q})" was not read'
            strong = False
    if found and all(f[0].level(f[1]) and f[0].heading_text(f[1]) == norm(first.strip(MARKUP)).lower().rstrip(":")
                     for f in found):
        strong = True  # a heading named by its whole text
    per = {}
    for f in found:
        per[id(f[0])] = per.get(id(f[0]), 0) + 1
    info["several"] = any(v > 1 for v in per.values())
    info["strong"] = info["strong"] or (strong and not info["why"])
    return (first + (f"-{last}" if last else "")), found, info


def where(pool: Pool, span: str, limit: int = 3) -> list[str]:
    hits = [f"{d.rel}:{a}" for d in pool.docs for a, _ in d.occurrences(span)]
    return hits[:limit] + ([f"and {len(hits) - limit} more"] if len(hits) > limit else [])


def short(span: str) -> str:
    return span if len(span) <= 60 else span[:57] + "..."


def shape(addr: str):
    """The form of an address: a file, a bracket marker, or a label's kind ("run ", "step "); None if none."""
    a = addr.strip().strip("`'\"")
    if PATH.match(a) or LINE_OF.match(a):
        return "file"
    if FENCED.match(a) or BRACKETS.match(a):
        return "marker"
    m = re.match(r"^([A-Za-z][A-Za-z.§ ]{0,20}?)\s*\d", a)
    return m.group(1).strip().lower() if m else None


def unescape(span: str) -> str:
    """A seat may escape the quote marks inside a quote: \\" stands for "."""
    return span.replace('\\"', '"').replace("\\'", "'")


def in_pool(pool: Pool, span: str) -> bool:
    return any(True for d in pool.docs for _ in d.occurrences(span))


def check_span(span, addr, pool, strict, bare=False, joined=False):
    """Return (reason or None, note or None, outcome) for one quoted span and the text after its "at"."""
    if not span:
        return "unpaid", "a quoted span is empty", "unpaid"
    if unescape(span) != span and not in_pool(pool, span) and in_pool(pool, unescape(span)):
        span = unescape(span)
    desc, found, info = places(pool, addr)
    if found == "reversed" and not bare:  # a backwards range is unpaid whether or not the span is in the pool
        return "unpaid", f"the line range in {desc} runs backwards", "unpaid"
    if not any(True for d in pool.docs for _ in d.occurrences(span)):
        if bare:  # a quote without the keyword may come from outside the pool: not judged
            return None, None, "skip"
        if joined and not (isinstance(found, list) and found):
            return None, (f'location not checked for "{short(span)}": it occurs nowhere in the pool, and its address '
                          f"names no place the filter can find"), "unchecked"
        return "unfound", f'"{short(span)}" occurs nowhere in the pool', "unfound"
    if found == "reversed":
        return "unpaid", f"the line range in {desc} runs backwards", "unpaid"
    elided = bool(ELLIPSIS.search(span))

    def at(lo, hi, a, b):  # an elided span must lie inside the place; a whole span need only touch it
        return lo <= a and b <= hi if elided else lo <= b and a <= hi
    hits = ", ".join(where(pool, span))
    if found == "missing":
        return "misplaced", f'"{short(span)}" is cited at {desc}, a file not in the pool; it occurs at {hits}', "misplaced"
    if found and any(at(lo, hi, a, b) for d, lo, hi, _ in found for a, b in d.occurrences(span)):
        if info["several"]:
            return None, (f'location not certain for "{short(span)}": {desc} begins more than one line in one file, '
                          f"and the words are in one of those places ({hits})"), "located"
        if info["why"]:
            return None, f'location not certain for "{short(span)}": it is at {desc}, where {info["why"]}', "located"
        return None, None, "located"
    for k, (name, plist) in enumerate(para_readings(pool, addr)):  # seats number paragraphs in more than one way
        if any(at(lo, hi, a, b) for d, lo, hi in plist for a, b in d.occurrences(span)):
            return None, (f'location not certain for "{short(span)}": it is at {desc} read as {name}'
                          + ("" if k else "")), "located"
    if found and any(at(lo, lz, a, b) for d, lo, _, lz in found for a, b in d.occurrences(span)):
        return None, (f'location not checked for "{short(span)}": it is further on in {desc}, past where the filter '
                      f"reads that record as ending; it occurs at {hits}"), "unchecked"
    if found and info["strong"] and not info["several"]:
        return "misplaced", f'"{short(span)}" is not at {desc}; it occurs at {hits}', "misplaced"
    if found:
        return None, (f'location not checked for "{short(span)}": it is not at {desc} as the filter reads that form '
                      f"of address; it occurs at {hits}"), "unchecked"
    if bare:
        return None, None, "skip"
    return ("unlocated" if strict else None), (f'location not checked for "{short(span)}": the filter found no place in the '
                                               f"pool that the address names; the words occur at {hits}"), "unchecked"


def split_span(raw: str):
    """A span holding two quotes run together, as (span, its own address or None) pairs; else the span itself."""
    if '"' not in raw:
        return [(raw, None)]
    pieces, addrs, pos = [], [], 0
    for m in SPLIT.finditer(raw):
        if not m.group(0).strip(' "'):
            return [(raw, None)]
        pieces.append(raw[pos:m.start()])
        addrs.append(m.group("addr"))
        pos = m.end()
    pieces.append(raw[pos:])
    if len(pieces) < 2 or any('"' in p for p in pieces):
        return [(raw, None)]
    return list(zip(pieces, addrs + [None]))


def check_quotes(ev: str, pool: Pool, strict: bool):
    """Return (reason or None, note or None, located count, unchecked count)."""
    notes, reason, located, unchecked = [], None, 0, 0
    order = {r: i for i, r in enumerate(REASONS)}
    taken = []
    jobs = []
    ev = COMMAND_ANY.sub(lambda c: " " * len(c.group(0)), ev)  # a command's output is not a citation
    ev = CASE_ANY.sub(lambda c: " " * len(c.group(0)), ev)  # nor is a counter-case's fill
    pos = 0
    while True:
        m = QUOTE_AT.search(ev, pos)
        if not m:
            break
        g = "a" if m.group("a") is not None else "b" if m.group("b") is not None else "c"
        close = CLOSE[ev[m.start(g) - 1]]
        stop = SEGMENT_END.search(ev, m.end(g))
        limit = stop.start() if stop else len(ev)
        best = (m.end(g), m.end())
        later = [(m.end(g) + 1 + c.start(), m.end(g) + 1 + c.end())
                 for c in re.finditer(re.escape(close) + r"\s+at\s+", ev[m.end(g) + 1:limit])]
        for end, addr_at in reversed(later):  # a quote holding quotes: the longest reading in the pool
            longer = norm(ev[m.start(g):end])
            if in_pool(pool, longer) or in_pool(pool, unescape(longer)):
                best = (end, addr_at)
                break
        taken.append((m.start(), best[1]))
        for span, own in split_span(ev[m.start(g):best[0]]):
            jobs.append((norm(span), own or ev[best[1]:], False, False))
        pos = best[1]
    for m in QUOTE_ANY.finditer(ev):  # a later quote whose address comes before it: "... at [18]: quote "..." "
        if any(s <= m.start() < e for s, e in taken):
            continue
        span = norm(m.group("a") or m.group("b") or m.group("c"))
        taken.append((m.start(), m.end()))
        b = ADDR_BEFORE.search(ev[max(0, m.start() - 80):m.start()])
        before = re.split(r"\b(?:at|against|vs\.?|versus|compared\s+(?:with|to))\s+", b.group("addr"))[-1].strip() \
            if b else ""
        if before and isinstance(places(pool, before)[1], list) and places(pool, before)[1]:
            jobs.append((span, before, False, False))
        else:
            jobs.append((span, "", False, False))
    shapes = {shape(ev[e:]) for _, e in taken if ev[e - 4:e].strip().endswith("at")}
    for m in BARE_AT.finditer(ev):
        if any(s <= m.start() < e for s, e in taken):
            continue
        joined = bool(CONNECT.search(ev[:m.start()]))  # 'quote "A" at X, against "B" at Y': B is a quote too
        if joined or (m.group("intro") == "at" and shape(ev[m.end():]) in shapes - {None}):
            jobs.append((norm(m.group("a") or m.group("b") or m.group("c")), ev[m.end():], not joined, joined))
    for span, addr, bare, joined in jobs:
        r, n, outcome = check_span(span, addr, pool, strict, bare, joined)
        located += outcome == "located"
        unchecked += outcome == "unchecked"
        if n:
            notes.append(n)
        if r and (reason is None or order[r] < order[reason]):
            reason = r
    return reason, "; ".join(notes) or None, located, unchecked


def check_rests_on(it: dict, pool: Pool | None, strict: bool = False):
    """Return (status, reason or None, note or None) for an item's rests_on.

    status is one of: missing, default, checked (the source is where it says), failed.
    """
    value = (it.get("rests_on") or "").strip()
    if value.lower() in ("", "null", "none"):
        return "missing", None, "no rests_on"
    if value.lower().rstrip(".") == "default":
        if it.get("verdict", "").strip().lower() == "clean":
            return "default", None, None
        return "failed", "unpaid", "rests_on: default names no source; a drawback names the premise it rests on"
    src = PREMISE.sub(lambda m: m.group(1) + " ", value).strip(" ;")
    if not (QUOTE_AT.search(src) or COMMAND_IN.search(src)):
        return "failed", "unpaid", "rests_on: names no source (a quote with its address or a command with its output)"
    reason, note = None, None
    if QUOTE_AT.search(src):
        reason, note, located, unchecked = check_quotes(src, pool if pool is not None else Pool.empty(), strict)
        if pool is None:
            reason = reason if reason == "unpaid" else None  # without a pool only the form is checked
            note = note if reason else None
        else:
            it["_located"] = it.get("_located", 0) + located
            it["_unchecked"] = it.get("_unchecked", 0) + unchecked
    if note:
        note = "rests_on: " + note
    return ("failed" if reason else "checked"), reason, note


def judge_item(it: dict, pool: Pool | None, strict: bool = False, require: bool = False):
    """Return (reason, note) for a drawback that does not stand, (None, note) for one that stands."""
    ev = (it.get("evidence") or "").strip()
    if ev.lower() in ("", "null", "none"):
        return "unpaid", "no evidence"
    if not (QUOTE_START.match(ev) or COMMAND.match(ev)):
        return "unpaid", "evidence is neither a quote with an address nor a command with its output"
    note = None
    if pool is None and QUOTE_AT.search(ev):  # without a pool only the form is checked: empty spans, backwards ranges
        reason, note, _, _ = check_quotes(ev, Pool.empty(), strict)
        if reason == "unpaid":
            return reason, note
        note = None
    if pool is not None and QUOTE_AT.search(ev):
        reason, note, it["_located"], it["_unchecked"] = check_quotes(ev, pool, strict)
        if reason:
            return reason, note
    status, reason, rnote = check_rests_on(it, pool, strict)
    it["_rests"] = status
    note = "; ".join(n for n in (note, rnote) if n) or None
    if reason:
        return reason, note
    if status == "missing" and require:
        return "unpaid", note
    if (it.get("changes") or "").strip().lower() not in MATERIAL:
        return "immaterial", "changes names no result, decided item, number or published text"
    return None, note


def filter_items(items, pool, strict=False, require=False):
    summary = {"kept": 0, "demoted": {r: 0 for r in REASONS}, "passed": 0, "quotes_located": 0,
               "quotes_not_checked": 0, "rests_on_checked": 0, "rests_on_failed": 0, "rests_on_missing": 0,
               "rests_on_default": 0}

    def count(status):
        if status in ("checked", "failed"):
            summary["rests_on_checked"] += 1
        if status in ("failed", "missing", "default"):
            summary["rests_on_" + status] += 1

    for it in items:
        verdict = it.get("verdict", "").strip().lower()
        if verdict != "drawback":
            summary["passed"] += 1
            if verdict == "clean":  # the verdict stands; its premise's source is checked and noted
                status, _, note = check_rests_on(it, pool, strict)
                count(status)
                summary["quotes_located"] += it.pop("_located", 0)
                summary["quotes_not_checked"] += it.pop("_unchecked", 0)
                if note:
                    it["filter_note"] = note
            continue
        why, note = judge_item(it, pool, strict, require)
        count(it.pop("_rests", None))
        summary["quotes_located"] += it.pop("_located", 0)
        summary["quotes_not_checked"] += it.pop("_unchecked", 0)
        if note:
            it["filter_note"] = note
        if why:
            it["verdict"], it["filter_reason"] = "note", why
            summary["demoted"][why] += 1
        else:
            summary["kept"] += 1
    return summary


def render(items) -> str:
    keys = ["item", "verdict", "filter_reason", "filter_note", "drawbackClass", "abstainReason", "evidence", "rests_on",
            "changes", "potential", "defectCount", "rationale"]
    return "\n\n".join("\n".join(f"{k}: {it[k]}" for k in keys if k in it) for it in items) + "\n"


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "src.md").write_text("Line one says the merge keeps\nthe resident's name.\n", encoding="utf-8")
        (root / "runs.md").write_text("Run 41: Failed\nRun 42: Passed\nRun 4: Passed\n", encoding="utf-8")
        (root / "ops.md").write_text("Run 7 started\nRun duration 4h\nPeak 31 GB\nRun 8 started\nPeak 18 GB\n\n"
                                     "## 3. Terms and Conditions\n\nTen days notice.\n\n## v2\n\nAdded the flag.\n\n"
                                     "## v2.1\n\nRemoved the flag.\n\nFig. 1 shows the curve drops early.\n\nFig. 3 is flat.\n"
                                     "unable to retry\n", encoding="utf-8")
        (root / "rfc.txt").write_text("Header\n\x0c\nMUST NOT reuse a nonce.\n", encoding="utf-8")
        (root / "tests.txt").write_text("Test A: Passed\nTest B: Broke\n\n[1] Adams 2018.\n[3] Smith 2020.\n\n"
                                        "Appendix. The threshold was set to 5.\n", encoding="utf-8")
        (root / "bold.md").write_text("# Report\n\n**Results**\n\nRecall dropped to 0.41.\n\n**Discussion**\n\n"
                                      "The cache is fine.\n", encoding="utf-8")
        (root / "setext.txt").write_text("Intro\n=====\n\nHello there.\n\nResults\n-------\n\nThe cache is never "
                                         "invalidated.\n\nNotes\n-----\n\nNothing else.\n", encoding="utf-8")
        (root / "cap.md").write_text("Table 2: Accuracy by split.\n\n| split | acc |\n| dev | 0.62 |\n\nLater prose.\n",
                                     encoding="utf-8")
        (root / "pat.txt").write_text("[0011] First.\n\n[0012] The locking ring is removable without tools.\n\n"
                                      "[0013] Third.\n", encoding="utf-8")
        (root / "log.txt").write_text("Run 42: config B\n\nstatus: FAILED\n\nRun 43: config C\n\nstatus: OK\n",
                                      encoding="utf-8")
        (root / "paper_III.md").write_text("[12] The bound holds.\n", encoding="utf-8")
        (root / "paper_III_supplement.md").write_text("[12] The bound is tight only for n > 3.\n", encoding="utf-8")
        (root / "para2.md").write_text("# Title\n\nFirst para.\n\nSecond para.\n\nOur estimator is biased.\n\n"
                                       "[3] Chen, 2020.\n", encoding="utf-8")
        (root / "lvl.md").write_text("## Results\n\nNothing yet.\n\n## Appendix\n\n### Results\n\n"
                                     "Latency rose by 40%.\n", encoding="utf-8")
        (root / "code.py").write_text("def merge(a):\n    return a\n\ndef merge_names(b):\n"
                                      "    raise NotImplementedError\n", encoding="utf-8")
        (root / "readme.md").write_text("## Install\n\nRun the setup.\n\n```\n# install deps\npip install x\n```\n\n"
                                        "Then set CACHE_DIR before the first run.\n\n## Use\n\nCall it.\n",
                                        encoding="utf-8")
        (root / "exp.md").write_text("## Experiment 1\n\n### Results\n\nRecall dropped to 0.52.\n\n## Experiment 2\n\n"
                                     "### Results\n\nRecall held at 0.61.\n", encoding="utf-8")
        (root / "a.log").write_text("Run 42: Crashed with OOM at step 900\n", encoding="utf-8")
        (root / "b.log").write_text("Run 42: Finished\n", encoding="utf-8")
        (root / "para.md").write_text("First words.\n\nSecond words.\n\nThird words.\n", encoding="utf-8")
        (root / "logs").mkdir()
        (root / "logs" / "runs.md").write_text("Run 41: Retried\n", encoding="utf-8")
        (root / "report.md").write_text("## Results\n\nRecall was 0.81.\n\n## Results (rerun)\n\nRecall was 0.79.\n",
                                        encoding="utf-8")
        (root / "paper.md").write_text("# Paper\n\n=== [12] ===\nThe loading is u.\n\n=== [12.1] ===\n"
                                       "The price is ln 2.\n\n## Refs\n\n[7] A. Author, Title, J. 1 (2020).\n"
                                       "[8] B. Author, Other, J. 2 (2021).\n", encoding="utf-8")
        (root / ".github").mkdir()
        (root / ".github" / "ci.yml").write_text("name: checks\nruns-on: ubuntu\n", encoding="utf-8")
        (root / "banner.log").write_text("================\nRun 42: config B\n================\nloss diverged at step 900\n"
                                         "status: FAILED\n================\nRun 43: config C\n================\n"
                                         "status: OK\n", encoding="utf-8")
        (root / "div.md").write_text("## Run 41\nstatus: Stopped\n~~~~~~~~\n## Run 42\nstatus: Crashed\n", encoding="utf-8")
        (root / "lines.txt").write_text("one alpha\ntwo beta\nthree gamma\nfour delta\nfive epsilon\nsix zeta\n",
                                        encoding="utf-8")
        (root / "cp.txt").write_bytes("Ordered a caf\u00e9 au lait.\n".encode("cp1252"))
        (root / "hd.md").write_text("## 3. Terms and Conditions\n\nTen days notice.\n\n## 4. Fees\n\nNo fees.\n",
                                    encoding="utf-8")
        (root / "p4.md").write_text("One.\n\nTwo.\n\nThree.\n\nFour.\n", encoding="utf-8")
        (root / "cl.md").write_text("Intro.\n1. First clause.\n2. Second clause.\n3. Third clause.\n", encoding="utf-8")
        (root / "alpha2.txt").write_text("test a smaller batch\n\nTest B: other\nmore words\n", encoding="utf-8")
        (root / "esc.md").write_text('keys = ["run"] here\nhe wrote "Run 4" at once\n', encoding="utf-8")
        (root / "conf.ini").write_text("# cache settings\nsize = 10\n# network settings\nport = 80\n", encoding="utf-8")
        (root / "hy.md").write_text("The run is non-deterministic.\n", encoding="utf-8")
        (root / "sec.md").write_text("## 3 Methods\n\nWe train.\n\n## 3.1 Data\n\nWe use CIFAR.\n\n## 4 Results\n\n"
                                     "Acc 0.9.\n", encoding="utf-8")
        pool = Pool(root)
        cases = [
            ("a dotfile folder keeps its dot", 'quote "runs-on: ubuntu" at .github/ci.yml:2', "result", None),
            ("a dotfile path, wrong line", 'quote "runs-on: ubuntu" at .github/ci.yml:1', "result", "misplaced"),
            ("a log banner is not a heading, right record", 'quote "status: FAILED" at banner.log Run 42', "result", None),
            ("a log banner is not a heading, wrong record", 'quote "status: OK" at banner.log Run 42', "result",
             "misplaced"),
            ("a tilde divider above a heading is not a fence", 'quote "status: Crashed" at div.md ## Run 41', "result",
             "misplaced"),
            ("a list of lines with an Oxford comma", 'quote "six zeta" at lines.txt lines 2, 4, and 6', "result", None),
            ("a list of lines, none holds the quote", 'quote "five epsilon" at lines.txt lines 2, 4, and 6', "result",
             "misplaced"),
            ("a range written with to", 'quote "three gamma" at lines.txt lines 2 to 3', "result", None),
            ("a paragraph of a named file", 'quote "Second words." at paragraph 2 of para.md', "result", None),
            ("a paragraph of a named file, wrong paragraph", 'quote "Third words." at paragraph 1 of para.md', "result",
             "misplaced"),
            ("a number ends at a decimal point", 'quote "Recall was 0" at report.md ## Results', "result", "unfound"),
            ("a hyphen joins a word", 'quote "deterministic" at hy.md:1', "result", "unfound"),
            ("an ellipsis in parentheses", 'quote "Run the (...) setup." at readme.md:3', "result", None),
            ("a comma-joined quote that occurs nowhere", 'quote "Failed" at runs.md:1, "Nothing like it" at runs.md:2',
             "result", "unfound"),
            ("two quotes joined by a semicolon", 'quote "Failed"; "Passed" at runs.md:2', "result", "misplaced"),
            ("a comment in a config file is not a heading: not checked, kept",
             'quote "port = 80" at conf.ini # cache settings', "result", None),
            ("a hint naming a file not in the pool places nothing: kept", 'quote "Failed" at Run 42 (gone.md)',
             "result", None),
            ("a quote inside a command's output is not a citation",
             'quote "Failed" at runs.md:1; command `python x.py` -> `quote "B2" at b.md:2`', "result", None),
            ("escaped quote marks inside a quote", 'quote "keys = [\\"run\\"] here" at esc.md:1', "result", None),
            ("a quote holding a quote with its own at", 'quote "he wrote "Run 4" at once" at esc.md:2', "result", None),
            ("a quote holding a quote, wrong place", 'quote "he wrote "Run 4" at once" at esc.md:1', "result",
             "misplaced"),
            ("a text file not in UTF-8 is still read", 'quote "a caf\u00e9 au lait" at cp.txt:1', "result", None),
            ("a backwards range is unpaid even when the span is absent", 'quote "Nowhere at all" at runs.md:2-1',
             "result", "unpaid"),
            ("a heading cited without its number", 'quote "Ten days notice." at ## Terms and Conditions', "result",
             None),
            ("a heading cited by its first word", 'quote "Ten days notice." at Terms', "result", None),
            ("a heading cited without its number never demotes", 'quote "No fees." at ## Terms and Conditions',
             "result", None),
            ("paragraphs listed with and", 'quote "Four." at paragraphs 2 and 4 of p4.md', "result", None),
            ("paragraphs listed with and, wrong paragraph", 'quote "Three." at paragraphs 2 and 4 of p4.md', "result",
             "misplaced"),
            ("a numbered clause read as a paragraph", 'quote "Second clause." at paragraph 2 of cl.md', "result", None),
            ("a numbered clause, wrong clause", 'quote "Third clause." at paragraph 2 of cl.md', "result", "misplaced"),
            ("GitHub line anchors", 'quote "three gamma" at lines.txt#L2-L3', "result", None),
            ("GitHub line anchors, wrong lines", 'quote "three gamma" at lines.txt#L5-L6', "result", "misplaced"),
            ("a paragraph hint naming no file is read loosely", 'quote "Third words." at ¶2 (nosuch)', "result", None),
            ("a lowercase line is not a lettered label", 'quote "more words" at alpha2.txt Test A', "result", None),
            ("a section keeps its numbered subsections", 'quote "We use CIFAR." at sec.md section 3', "result", None),
            ("paid quote, material", 'quote "the merge keeps the resident\'s name" at src.md:1', "result", None),
            ("paid command, material", "command `python check.py` -> `3 != 4`", "number", None),
            ("a command with its inputs noted before the arrow is paid",
             'command `python check.py v.md` (item T2: quote "Gone" at runs.md:1; pool (two files)) -> `3 != 4`', "number",
             None),
            ("no evidence", "", "result", "unpaid"),
            ("prose evidence", "the text seems to imply otherwise", "result", "unpaid"),
            ("quote with no address", 'quote "the merge keeps"', "result", "unpaid"),
            ("quote not in pool", 'quote "the merge drops the name" at src.md:1', "result", "unfound"),
            ("two quotes, both in pool", 'quote "the merge keeps" at src.md:1; quote "Line one says" at src.md:1',
             "result", None),
            ("two quotes, second not in pool",
             'quote "the merge keeps" at src.md:1; quote "the name is dropped" at src.md:2', "result", "unfound"),
            ("paid but changes none", "command `python check.py` -> `ok`", "none", "immaterial"),
            ("paid, changes missing", 'quote "the merge keeps" at src.md:1', "", "immaterial"),
            ("review example: label names another record", 'quote "Failed" at Run 42', "result", "misplaced"),
            ("label names the right record", 'quote "Failed" at Run 41', "result", None),
            ("file and line, wrong line", 'quote "Failed" at runs.md:2', "result", "misplaced"),
            ("file and line, right line", 'quote "Failed" at runs.md:1', "result", None),
            ("line range covers it", 'quote "Passed" at runs.md lines 2-3', "result", None),
            ("near-miss label Run 4 is not Run 42", 'quote "Failed" at Run 4', "result", "misplaced"),
            ("fenced marker", 'quote "The price is ln 2." at === [12.1] ===', "result", None),
            ("marker names the paragraph before", 'quote "The price is ln 2." at [12]', "result", "misplaced"),
            ("marker range", 'quote "The price is ln 2." at [12]-[12.1] (paper)', "result", None),
            ("reference label", 'quote "Other, J. 2" at [8]', "result", None),
            ("heading names its section", 'quote "The loading is u." at # Paper', "result", None),
            ("prose after the address", 'quote "Failed" at Run 41, against "Passed" at Run 42', "result", None),
            ("ellipsis inside a span", 'quote "Line one ... resident\'s name" at src.md:1-2', "result", None),
            ("curly quote marks", 'quote “Failed” at Run 41', "result", None),
            ("unresolvable address stays, with a note", 'quote "Failed" at Table 9', "result", None),
            ("second quote misplaced", 'quote "Failed" at Run 41; quote "Passed" at Run 41', "result", "misplaced"),
            ("a later quote with no address stays, with a note", 'quote "Failed" at Run 41; quote "Passed"', "result",
             None),
            ("a later quote with its address before it", 'quote "Failed" at Run 41; also at Run 41: quote "Passed"',
             "result", "misplaced"),
            ("empty span", 'quote "   " at runs.md:1', "result", "unpaid"),
            ("backwards range", 'quote "Passed" at runs.md:3-2', "result", "unpaid"),
            ("file not in the pool", 'quote "Failed" at missing.md:1', "result", "misplaced"),
            ("exact path beats a shorter one", 'quote "Retried" at logs/runs.md:1', "result", None),
            ("exact path, words elsewhere", 'quote "Failed" at logs/runs.md:1', "result", "misplaced"),
            ("line N of a file", 'quote "Failed" at line 1 of runs.md', "result", None),
            ("bare span after the first, misplaced", 'quote "Failed" at Run 41, and "Passed" at Run 41', "result",
             "misplaced"),
            ("file and L-number", 'quote "Failed" at runs.md L2', "result", "misplaced"),
            ("prose after a bare span is not an address", 'quote "Failed" at Run 41, where "Passed" at m = 0 holds',
             "result", None),
            ("file stem and line", 'quote "Failed" at runs:1', "result", None),
            ("file stem and wrong line", 'quote "Failed" at runs:2', "result", "misplaced"),
            ("name before a marker", 'quote "The price is ln 2." at paper [12.1]', "result", None),
            ("unknown name before a marker: every file read, with a note", 'quote "The price is ln 2." at MS19 [12]',
             "result", None),
            ("paragraph number, no markers", 'quote "Recall was 0.81." at ¶2 (report)', "result", None),
            ("paragraph number, wrong paragraph", 'quote "Recall was 0.81." at ¶4 (report)', "result", "misplaced"),
            ("paragraph number that is a line number", 'quote "Second words." at ¶3 (para)', "result", None),
            ("paragraph number, neither paragraph nor line", 'quote "First words." at ¶3 (para)', "result", "misplaced"),
            ("two-character quote", 'quote "42" at runs.md:2', "result", None),
            ("lines N to M", 'quote "Passed" at runs.md lines 2 to 3', "result", None),
            ("file, colon, line", 'quote "Failed" at runs.md: line 2', "result", "misplaced"),
            ("file, comma, label", 'quote "Failed" at runs.md, Run 42', "result", "misplaced"),
            ("a record line that starts like a label", 'quote "Peak 31 GB" at Run 7', "result", None),
            ("heading text with 'and'", 'quote "Ten days notice." at ## Terms and Conditions', "result", None),
            ("version heading v2 is not v2.1", 'quote "Removed the flag." at ## v2', "result", "misplaced"),
            ("heading address matches headings only", 'quote "Recall was 0.79." at ## Results', "result",
             "misplaced"),
            ("numbered section", 'quote "Ten days notice." at section 3', "result", None),
            ("figure label", 'quote "the curve drops" at Fig. 3', "result", "misplaced"),
            ("a form feed is not a line break", 'quote "MUST NOT reuse" at rfc.txt:3', "result", None),
            ("part of a word is not a quote", 'quote "able to retry" at runs.md:1', "result", "unfound"),
            ("elided span across two records", 'quote "Failed ... Passed" at Run 41', "result", "misplaced"),
            ("bare span after a semicolon", 'quote "Failed" at Run 41; "Passed" at runs.md:1', "result", "misplaced"),
            ("label without a number", 'quote "Broke" at Test A', "result", "misplaced"),
            ("past a blank line, before the next record: kept with a note", 'quote "set to 5" at [3]', "result", None),
            ("file with its line in parentheses", 'quote "Failed" at runs.md (line 2)', "result", "misplaced"),
            ("line with its file in parentheses", 'quote "Failed" at line 1 (runs.md)', "result", None),
            ("heading slug", 'quote "Ten days notice." at ops.md#v2', "result", "misplaced"),
            ("heading slug, right section", 'quote "Ten days notice." at ops.md#3-terms-and-conditions', "result",
             None),
            ("a label not in the named file is not the whole file", 'quote "Failed" at runs.md Run 99', "result",
             None),
            ("heading near-miss", 'quote "Recall was 0.79" at ## Results', "result", "misplaced"),
            ("bold line as a heading", 'quote "Recall dropped to 0.41." at **Results**', "result", None),
            ("bold line as a heading, wrong section", 'quote "The cache is fine." at **Results**', "result", "misplaced"),
            ("setext heading", 'quote "The cache is never invalidated" at setext.txt, Results', "result", None),
            ("setext heading, wrong section", 'quote "Nothing else." at setext.txt, Results', "result", "misplaced"),
            ("a caption and its table", 'quote "| dev | 0.62 |" at Table 2', "result", None),
            ("zero-padded paragraph marker", 'quote "The locking ring is removable" at ¶12 (pat)', "result", None),
            ("a log record past a blank line: kept with a note", 'quote "status: FAILED" at log.txt Run 42', "result",
             None),
            ("a log record, the next record's words", 'quote "status: OK" at log.txt Run 42', "result", "misplaced"),
            ("file hint by stem, not a longer name", 'quote "tight only for n" at [12] (paper_III)', "result",
             "misplaced"),
            ("file and a label in parentheses", 'quote "Failed" at runs.md (Run 42)', "result", "misplaced"),
            ("file, colon, L-number", 'quote "Failed" at runs.md:L2', "result", "misplaced"),
            ("lines N through M", 'quote "Passed" at runs.md lines 1 through 2', "result", None),
            ("paragraph number read without headings", 'quote "Our estimator is biased." at ¶3 (para2)', "result",
             None),
            ("heading level is part of the address", 'quote "Latency rose by 40%" at ## Results (lvl)', "result",
             "misplaced"),
            ("an underscore continues a word", 'quote "raise NotImplementedError" at code.py, def merge', "result",
             "misplaced"),
            ("a comment in a code fence is not a heading", 'quote "Then set CACHE_DIR" at readme.md ## Install',
             "result", None),
            ("a heading under its parent heading", 'quote "Recall dropped to 0.52." at exp.md ### Results (Experiment 2)',
             "result", "misplaced"),
            ("a label then its file after a comma", 'quote "Crashed with OOM" at Run 42, b.log', "result", "misplaced"),
            ("a file then unreadable words: not the whole file", 'quote "Failed" at runs.md, 2nd line', "result",
             None),
            ("two quotes sharing one address", 'quote "Failed" and "Passed" at runs.md lines 1-2', "result", None),
            ("two quotes, the first addressed in parentheses",
             'quote "Failed" (Run 41) against "Passed" at Run 42', "result", None),
            ("a joined quote that is in no file", 'quote "Failed" at Run 41 against "Exploded" at Run 42', "result",
             "unfound"),
            ("a joined quote at a different kind of address", 'quote "Failed" at runs.md:1 vs "Passed" at Run 41',
             "result", "misplaced"),
            ("a joined quote with 'in'", 'quote "Failed" at Run 41 against "Passed" in Run 41', "result", "misplaced"),
            ("a joined quote in backticks", 'quote "Failed" at Run 41 vs `Passed` at Run 41', "result", "misplaced"),
            ("the address just before a quote", 'quote "Failed" at Run 41 against Run 42: quote "Passed"', "result",
             None),
            ("a list of lines", 'quote "Failed" and "Passed" at runs.md L1 and L2', "result", None),
            ("a list of lines, words on the last", 'quote "Passed" at runs.md:1,3', "result", None),
            ("a list of lines, words elsewhere", 'quote "Failed" at runs.md:2,3', "result", "misplaced"),
            ("bracketed ellipsis", 'quote "the merge keeps [...] name" at src.md:1-2', "result", None),
            ("four-dot ellipsis", 'quote "Line one says.... resident\'s name" at src.md:1-2', "result", None),
        ]
        fails = 0
        for name, ev, ch, want in cases:
            got, note = judge_item({"verdict": "drawback", "evidence": ev, "changes": ch}, pool)
            ok = got == want
            fails += not ok
            print(("PASS" if ok else "FAIL"), name, "->", got, "|", note or "")
        got, note = judge_item({"verdict": "drawback", "evidence": 'quote "Failed" at Run 42', "changes": "result"}, pool)
        ok = note == '"Failed" is not at Run 42; it occurs at runs.md:1'
        fails += not ok
        print(("PASS" if ok else "FAIL"), "misplaced note says where the words are ->", note)
        got, _ = judge_item({"verdict": "drawback", "evidence": 'quote "Failed" at Table 9', "changes": "result"}, pool,
                            strict=True)
        ok = got == "unlocated"
        fails += not ok
        print(("PASS" if ok else "FAIL"), "strict address demotes an unresolvable address ->", got)
        got = [judge_item({"verdict": "drawback", "evidence": 'quote "Ten days notice." at ## Terms and Conditions',
                           "changes": "result"}, pool, strict=True)[0],
               judge_item({"verdict": "drawback", "evidence": 'quote "Failed" at runs.md:2-1', "changes": "result"},
                          None)[0]]
        ok = got == [None, "unpaid"]
        fails += not ok
        print(("PASS" if ok else "FAIL"), "strict keeps a heading named without its number; no pool, a backwards range ->",
              got)
        aliased = Pool(root, {"MS": "paper.md"})
        got = [judge_item({"verdict": "drawback", "evidence": f'quote "The price is ln 2." at MS:{n}',
                           "changes": "result"}, aliased)[0] for n in (7, 4)]
        ok = got == [None, "misplaced"]
        fails += not ok
        print(("PASS" if ok else "FAIL"), "an alias names a pool file ->", got)
        # rests_on: the one premise a verdict falls without, and the counter-case form of evidence
        good = 'quote "Failed" at runs.md:1'
        rests = [
            ("rests_on quote absent from the pool demotes the drawback",
             {"rests_on": 'the run failed <- quote "Exploded" at runs.md:1'}, False, "unfound", "rests_on: "),
            ("rests_on quote at the wrong place demotes the drawback",
             {"rests_on": 'the run failed <- quote "Failed" at runs.md:2'}, False, "misplaced", "rests_on: "),
            ("rests_on with its source in place keeps the drawback",
             {"rests_on": 'run 41 failed <- quote "Failed" at runs.md:1'}, False, None, None),
            ("joint premises, each with its source",
             {"rests_on": 'run 41 failed <- quote "Failed" at runs.md:1; run 42 passed <- quote "Passed" at runs.md:2'},
             False, None, None),
            ("a premise that is a span word for word, given as the quote alone",
             {"rests_on": 'quote "Passed" at Run 42'}, False, None, None),
            ("a premise read from a command", {"rests_on": "the totals differ <- command `python t.py` -> `3 != 4`"},
             False, None, None),
            ("a premise with no source is unpaid", {"rests_on": "the run failed"}, False, "unpaid", "rests_on: "),
            ("default names no source on a drawback", {"rests_on": "default"}, False, "unpaid", "rests_on: "),
            ("no rests_on keeps the drawback, with a note", {}, False, None, "no rests_on"),
            ("no rests_on under --require-rests-on is unpaid", {}, True, "unpaid", "no rests_on"),
            ("null rests_on under --require-rests-on is unpaid", {"rests_on": "null"}, True, "unpaid", "no rests_on"),
            ("a counter-case after a quote is paid, and its fill is no citation",
             {"evidence": 'quote "Failed" at runs.md:1; case `the log reads "Passed" at runs.md:1` -> `Run 41 is not the '
                          'only one logged`', "rests_on": 'quote "Failed" at runs.md:1'}, False, None, None),
            ("evidence that begins with a case is unpaid",
             {"evidence": "case `Run 42 failed` -> `Run 41 is not the only failure`"}, False, "unpaid", None),
        ]
        for name, extra, require, want, start in rests:
            it = {"verdict": "drawback", "evidence": good, "changes": "result", **extra}
            got, note = judge_item(it, pool, require=require)
            ok = got == want and (start is None or (note or "").startswith(start) or start in (note or ""))
            ok = ok and (start is not None or not (note or "").startswith("rests_on"))
            fails += not ok
            print(("PASS" if ok else "FAIL"), name, "->", got, "|", note or "")
        cl = parse('item: C1\nverdict: clean\nrests_on: run 42 failed <- quote "Failed" at Run 42\nrationale: fine\n\n'
                   'item: C2\nverdict: clean\nrests_on: default\n\n'
                   'item: C3\nverdict: clean\nrests_on: run 41 failed <- quote "Failed" at Run 41\n\n'
                   'item: C4\nverdict: abstain\nabstainReason: evidence\nrests_on: null\n')
        s = filter_items(cl, pool)
        ok = [c["verdict"] for c in cl] == ["clean", "clean", "clean", "abstain"] and \
            cl[0].get("filter_note", "").startswith("rests_on: ") and "filter_note" not in cl[1] and \
            "filter_note" not in cl[2] and "filter_note" not in cl[3] and s["rests_on_failed"] == 1 and \
            s["rests_on_checked"] == 2 and s["rests_on_default"] == 1 and s["rests_on_missing"] == 0 and \
            s["passed"] == 4 and "rests_on: run 42 failed" in render(cl)
        fails += not ok
        print(("PASS" if ok else "FAIL"), "a clean keeps its verdict; a misplaced rests_on is noted and counted ->", s)
    text = ("item: K1\nverdict: clean\nrationale: fine\n\nitem: K2\nverdict: drawback\ndrawbackClass: X\n"
            "evidence: none\nchanges: result\nrationale: a doubt\n  that wraps\npotential: a campaign look\n")
    items = parse(text)
    s = filter_items(items, None)
    want = {"kept": 0, "demoted": {"unpaid": 1, "unfound": 0, "misplaced": 0, "unlocated": 0, "immaterial": 0},
            "passed": 1, "quotes_located": 0, "quotes_not_checked": 0, "rests_on_checked": 0, "rests_on_failed": 0,
            "rests_on_missing": 1, "rests_on_default": 0}
    late = parse("item: R1\nverdict: drawback\nevidence: quote \"a b\" at x.md:1\nchanges: result\n"
                 "rests_on: simultaneity excludes independence <- quote \"a b\" at x.md:1\n"
                 "rests_on: a second premise <- quote \"c d\" at x.md:2\n")
    ok = late[0]["changes"] == "result" and late[0]["rests_on"] == ('simultaneity excludes independence <- quote "a b" at '
                                                                    'x.md:1; a second premise <- quote "c d" at x.md:2')
    fails += not ok
    print(("PASS" if ok else "FAIL"), "a rests_on line after changes is its own field, and a repeat joins ->", late[0])
    dup = parse("item: K3\nverdict: drawback\nevidence: quote \"a b c\" at x.md:1\nevidence: quote \"d e f\" at y.md:1\n")
    ok = s == want and dup[0]["evidence"] == 'quote "a b c" at x.md:1; quote "d e f" at y.md:1' and items[1]["rationale"] == "a doubt that wraps" and items[1]["potential"] == "a campaign look"
    fails += not ok
    print(("PASS" if ok else "FAIL"), "parse and summary", s)
    print("selftest failures:", fails)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # a console that cannot print a quoted character still runs
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("verdicts", nargs="?")
    ap.add_argument("--pool")
    ap.add_argument("--out")
    ap.add_argument("--strict-address", action="store_true")
    ap.add_argument("--require-rests-on", action="store_true",
                    help="demote as unpaid a drawback with no rests_on (for seats whose schema carries the field)")
    ap.add_argument("--alias", action="append", default=[], metavar="NAME=FILE",
                    help="a short name the seats use for a pool file, e.g. MS=manuscript.txt (repeatable)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    if not a.verdicts:
        ap.error("give a verdicts file, or --selftest")
    src = Path(a.verdicts)
    items = parse(src.read_text(encoding="utf-8"))
    aliases = dict(x.split("=", 1) for x in a.alias)
    summary = filter_items(items, Pool(Path(a.pool), aliases) if a.pool else None, a.strict_address,
                           a.require_rests_on)
    out = Path(a.out) if a.out else src.with_suffix(".filtered.md")
    out.write_text(render(items), encoding="utf-8")
    summary["out"] = str(out)
    print(json.dumps(summary))
