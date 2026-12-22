"""Verify every code example and printed result in Unit 6 notes.

Code is extracted from unit-06.md itself, so the notes and this script cannot
drift apart:

* every block containing a `>>>` session is replayed in a fresh interactive
  console and its output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version);
* every stand-alone Python script followed by a `text` block is run and its
  output compared with that block;
* the two Python blocks that are questions (no output block) are run and
  checked against their answers;
* the values stated in tables, prose, try answers, check answers and practice
  answers are asserted below, one block per example or question.

Sets of strings print in an order that depends on hash randomisation. To prove
that no output in the notes depends on that order, the whole check runs
several times, each under a different PYTHONHASHSEED.
"""
import code
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

SEEDS = ["0", "1", "2", "42", "12345"]
if os.environ.get("UNIT06_CHILD") != "1":
    for seed in SEEDS:
        env = {**os.environ, "PYTHONHASHSEED": seed, "UNIT06_CHILD": "1"}
        r = subprocess.run([sys.executable, __file__], env=env, capture_output=True, text=True)
        if r.returncode != 0:
            sys.stderr.write(f"FAILED with PYTHONHASHSEED={seed}\n{r.stdout}{r.stderr}")
            sys.exit(1)
        last = r.stdout.strip().splitlines()[-1]
    print(f"{last}  [passed under PYTHONHASHSEED = {', '.join(SEEDS)}]")
    sys.exit(0)

HERE = Path(__file__).parent
md = (HERE / "unit-06.md").read_text()
matches = list(re.finditer(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M))
blocks = [(m.group(1), textwrap.dedent(m.group(2))) for m in matches]
gaps = [md[matches[k].end():matches[k + 1].start()] if k + 1 < len(matches) else "" for k in range(len(matches))]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script": 0, "question": 0, "facts": 0}
text_done = set()


def must(fragment):
    """The notes must state this exact text."""
    assert fragment in md, f"not found in notes: {fragment!r}"


def run(src):
    f = TMP / "snippet.py"
    f.write_text(src)
    r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP)
    assert r.returncode == 0, f"{src}\n{r.stderr}"
    return r.stdout


def same_text(a, b):
    """Compare outputs line by line, ignoring trailing spaces (editors strip them)."""
    return [l.rstrip() for l in a.rstrip("\n").split("\n")] == [l.rstrip() for l in b.rstrip("\n").split("\n")]


# ---------- 1. Replay every >>> session -------------------------------------
def replay(session):
    console = code.InteractiveConsole({"__name__": "__main__"})
    pairs = []
    lines = session.rstrip("\n").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith(">>>") or line.startswith("..."):
            src = line[4:] if len(line) > 3 else ""
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                console.push(src)
            i += 1
            exp = []
            while i < len(lines) and not (lines[i].startswith(">>>") or lines[i].startswith("...")):
                exp.append(lines[i])
                i += 1
            if out.getvalue() or exp:
                pairs.append(("\n".join(exp), out.getvalue()))
        else:
            raise AssertionError(f"unexpected line in session: {line!r}")
    return pairs


# Error lines that are worded differently on newer Pythons. The notes keep the
# real 3.12 line; from the version given, this exact newer line is accepted too.
NEWER = [
    ((3, 14), "ValueError: too many values to unpack (expected 2)",
     "ValueError: too many values to unpack (expected 2, got 3)"),
    ((3, 14), "TypeError: unhashable type: 'list'",
     "TypeError: cannot use 'tuple' as a dict key (unhashable type: 'list')"),
    ((3, 14), "TypeError: unhashable type: 'list'",
     "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')"),
    ((3, 14), "TypeError: unhashable type: 'list'",
     "TypeError: cannot use 'list' as a set element (unhashable type: 'list')"),
    ((3, 14), "TypeError: unhashable type: 'list'",
     "TypeError: cannot use 'tuple' as a set element (unhashable type: 'list')"),
    ((3, 15), "AttributeError: 'tuple' object has no attribute 'append'",
     "AttributeError: 'tuple' object has no attribute 'append'. Did you mean to use a 'list' object?"),
    ((3, 15), "AttributeError: 'frozenset' object has no attribute 'add'",
     "AttributeError: 'frozenset' object has no attribute 'add'. Did you mean to use a 'set' object?"),
]


def same_error_line(notes_line, real_line):
    return notes_line == real_line or any(
        sys.version_info >= v and notes_line == old and real_line == new for v, old, new in NEWER)


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    first = exp.splitlines()[0] if exp else ""
    if first.startswith("Traceback"):
        return same_error_line(exp.splitlines()[-1], act.splitlines()[-1])
    return exp == act


for lang, body in blocks:
    if ">>> " not in body:
        continue
    assert lang == "python", body
    for exp, act in replay(body):
        assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
    checked["repl"] += 1

# ---------- 2. Scripts followed by their output -----------------------------
questions = []
for k, (lang, body) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    nxt_lang, nxt = blocks[k + 1] if k + 1 < len(blocks) else ("", "")
    if nxt_lang != "text" or len(gaps[k].strip()) > 60:
        questions.append(body)
        continue
    out = run(body)
    assert same_text(out, nxt), f"script output mismatch:\n{body}\n--- notes ---\n{nxt}\n--- real ---\n{out}"
    checked["script"] += 1
    text_done.add(k + 1)
assert text_done == {k for k, (l, _) in enumerate(blocks) if l == "text"}, "a text block is not checked"

# ---------- 3. Code blocks that are questions --------------------------------
# Before you start, check 2 (Unit 4 recall) and Q7 (question copy; the answer copy ran above)
assert len(questions) == 2, questions
assert "continue" in questions[0] and run(questions[0]) == "8\n10\n"
must("It prints `8` and then `10` on separate lines.")
assert "s = {}" in questions[1] and run(questions[1]) == "<class 'dict'>\n3\n"
checked["question"] = len(questions)

# ---------- 4. Values in tables, prose and answers ---------------------------
def fact(cond, what=""):
    assert cond, what
    checked["facts"] += 1

# Before you start
marks = [55, 72, 90, 64]
fact(marks[1:3] == [72, 90] and marks[-1] == 64); must("`marks[1:3]` is `[72, 90]`")
fact(sorted(["Sita", "Om", "Hari"], key=len) == ["Om", "Sita", "Hari"]); must("`['Om', 'Sita', 'Hari']`")

# 6.1 checks and try
fact(type((7)) is int and type((7,)) is tuple and type((7, 8)) is tuple and () == tuple())
a, b = 1, 2
a, b = b, a
fact((a, b) == (2, 1))
dob = (2006, 5, 14)
fact(dob[:1] + (6,) + dob[2:] == (2006, 6, 14)); must("`dob = dob[:1] + (6,) + dob[2:]`")
price_list = ("tea", 30), ("coffee", 80)
item, price = price_list[0]
fact(len(price_list) == 2 and price_list[1] == ("coffee", 80) and (item, price) == ("tea", 30))
must("`price_list[1]` is `('coffee', 80)`")

# 6.1 check 4: a tuple holding a list (review fix)
t = ([1], 2)
t[0].append(3)
fact(t == ([1, 3], 2)); must("`t` becomes `([1, 3], 2)`")
for bad in (t, ([70, 85], "Sita"), ([1, 2], 3), ([1], 2)):
    try:
        hash(bad)
        raise AssertionError(bad)
    except TypeError as e:
        fact(str(e) == "unhashable type: 'list'")
must('`{([1], 2): "x"}` is a `TypeError`')
fact(hash((27, 85)) == hash((27, 85)) and hash(("a", (1, 2))) is not None)
# 6.3 slice assignment on a list (review fix)
marks_l = [55, 72, 90]
marks_l[0:2] = [1, 2]
fact(marks_l == [1, 2, 90]); must("makes `marks` equal to `[1, 2, 90]`")
# 6.6 set operators: key views allowed on the right, list not; views accept - and &
fact({1, 2} | {3: 0}.keys() == {1, 2, 3} and {"a": 1, "b": 2}.keys() - {"a": 0}.keys() == {"b"})
fact({"a": 1}.keys() & {"a": 2}.keys() == {"a"} and {"a": 1}.keys() ^ {"b": 1}.keys() == {"a", "b"})
must("A list is not allowed.")
assert "Unit 5, topic 5.9)" not in md.split("You can read a slice")[1].split("###")[0]
assert "arbitrary" not in md and "Since Python 3.10 (released in 2021)" in md

# 6.2 table rows (t = (4, 1, 4, 9))
t = (4, 1, 4, 9)
for expr, shown in re.findall(r"^\| `([^`]+)`(?:, `[^`]+`)? \| [^|]+ \| `([^`]+)`", md, re.M):
    if expr in ("len(t)", "sum(t)", "sorted(t)"):
        fact(repr(eval(expr)) == shown, (expr, shown))
fact((max(t), min(t)) == (9, 1)); must("| `max(t)`, `min(t)` | largest, smallest element | `9`, `1` |")
fact(tuple([1, 2]) == (1, 2) and t.count(4) == 2 and t.index(9) == 3 and (9 in t) is True)
must("`t.count(4)` is `2`"); must("`t.index(9)` is `3`")
# 6.2 temperature example prose: total 149, 149/7 = 21.28...
temps = (18, 21, 24, 23, 19, 24, 20)
fact(sum(temps) == 149 and str(149 / 7).startswith("21.28") and round(149 / 7, 1) == 21.3)
# 6.2 check answers
fact(tuple("abc") == ("a", "b", "c"))
t = (5, 3, 5, 1)
fact(t.count(5) == 2 and t.index(5) == 0 and sorted(t) == [1, 3, 5, 5] and type(sorted(t)) is list)
# 6.2 try
scores = (45, 78, 92, 78, 60)
fact(len(scores) == 5 and sum(scores) == 353 and sum(scores) / 5 == 70.6)
fact(scores.index(78) == 1 and scores.count(78) == 2 and tuple(sorted(scores)) == (45, 60, 78, 78, 92))

# 6.3 checks and try
t = ("a", "b", "c", "d", "e")
fact((t[1], t[-2], t[1:4], t[::2], t[3:3]) == ("b", "d", ("b", "c", "d"), ("a", "c", "e"), ()))
fact(t[4:5] == ("e",) and t[10:20] == ())
fees = (12000, 15000, 15000, 18000, 20000, 22000)
fact(fees[3] == 18000 and fees[2:5] == (15000, 18000, 20000))
fact(fees[-2:] == (20000, 22000) and fees[::2] == (12000, 15000, 20000))

# 6.4 checks and try
fact((("Ram", 50) < ("Ram", 45)) is False)
fact(sorted([("Om", 3.2), ("Uma", 3.8), ("Bal", 3.5)], key=lambda r: r[1], reverse=True)
     == [("Uma", 3.8), ("Bal", 3.5), ("Om", 3.2)])
try:
    for name, marks_, roll in [("Sita", 78), ("Hari", 91)]:
        pass
    raise AssertionError("no error")
except ValueError as e:
    fact(str(e).startswith("not enough values to unpack (expected 3"))
must("`ValueError: not enough values to unpack (expected 3, got 2)`")
sales = [("chowmein", 25, 120), ("momo", 40, 150), ("samosa", 60, 25), ("tea", 90, 30)]
by_income = sorted(sales, key=lambda s: s[1] * s[2], reverse=True)
fact([s[0] for s in by_income] == ["momo", "chowmein", "tea", "samosa"])
fact([s[1] * s[2] for s in by_income] == [6000, 3000, 2700, 1500])
must("momo 6000, chowmein 3000, tea 2700 and samosa 1500")

# 6.5 checks and try
fact(list(zip("abc", [1, 2, 3, 4])) == [("a", 1), ("b", 2), ("c", 3)])
items, prices = ["momo", "tea", "samosa"], [150, 30, 25, 60]
fact(list(zip(items, prices)) == [("momo", 150), ("tea", 30), ("samosa", 25)])
fact(dict(zip(items, prices)) == {"momo": 150, "tea": 30, "samosa": 25})
must("`{'momo': 150, 'tea': 30, 'samosa': 25}`")
menu_pairs = [("momo", 150), ("tea", 30)]
food, cost = zip(*menu_pairs)
fact(food == ("momo", "tea") and cost == (150, 30))
must("`food, cost = zip(*menu)`")

# 6.6 example prose and checks
coding = set([3, 7, 12, 3, 15, 21, 7, 9])
football = {7, 9, 10, 18, 21}
fact(len([3, 7, 12, 3, 15, 21, 7, 9]) == 8 and len(coding) == 6)
fact(coding - football == {3, 12, 15} and football - coding == {10, 18})
fact(coding ^ football == (coding - football) | (football - coding))
A, B = {1, 2, 3}, {2, 3, 4}
fact((A | B, A & B, A - B, A ^ B) == ({1, 2, 3, 4}, {2, 3}, {1}, {1, 4}))
fact(A ^ B == (A | B) - (A & B))
bca = {"Sita", "Hari", "Gita", "Ram"}
bit = {"Ram", "Anil", "Gita"}
fact(len(bca & bit) == 2)
fact(sorted(bca | bit) == ["Anil", "Gita", "Hari", "Ram", "Sita"] and sorted(bca - bit) == ["Hari", "Sita"])
fact(sorted(bit - bca) == ["Anil"] and sorted(bca ^ bit) == ["Anil", "Hari", "Sita"])
must("`sorted(bca ^ bit)` is `['Anil', 'Hari', 'Sita']`")
# sets of strings really do vary in print order between seeds (claim in 6.6)
orders = {subprocess.run([PY, "-c", "print(set('banana'))"], capture_output=True, text=True,
                         env={**os.environ, "PYTHONHASHSEED": s}).stdout for s in map(str, range(12))}
fact(len(orders) > 1, "set('banana') prints in the same order for every seed")
fact(set(eval(o) == {"a", "b", "n"} for o in orders) == {True})
# set pop example: claim that 2 was returned
s = {1, 2, 3}
s.add(4); s.update([5, 6, 5]); s.remove(1)
fact(s.pop() == 2); must("it happened to return 2 here")

# 6.7 dictionary prose
fact({"tea": 25, "tea": 30} == {"tea": 30})  # noqa: F601 (duplicate key is the point)
must("`{\"tea\": 25, \"tea\": 30}` is `{'tea': 30}`")
fact(({"a": 1, "b": 2} == {"b": 2, "a": 1}) is True)
d = {"x": 1}
d.update({"x": 5, "y": 2})
fact(repr((d.popitem(), d)) == "(('y', 2), {'x': 5})"); must("It prints `('y', 2) {'x': 5}`")
students = {101: {"name": "Sita", "marks": {"Python": 78, "Maths": 85, "English": 80}}}
fact(students[101]["marks"]["Maths"] == 85); must('`students[101]["marks"]["Maths"]`, which is `85`')
fact(65 + 90 + 88 == 243 and 243 / 3 == 81.0)
shared = dict.fromkeys(["Sita", "Hari"], [])
shared["Sita"].append(1)
fact(shared["Hari"] == [1], "fromkeys shares one list")
fact(set(dir(frozenset())) >= {"union", "intersection"} and not hasattr(frozenset(), "add"))
# Q9 model answer values
marks_d = {"Sita": 78, "Hari": 91}
fact(repr(marks_d.items()) == "dict_items([('Sita', 78), ('Hari', 91)])")
fact(dict.fromkeys(["a", "b"], 0) == {"a": 0, "b": 0})

# Practice answers
fact(list(zip([1, 2, 3], "ab")) == [(1, "a"), (2, "b")])                          # Q3, Q11
t = (10, 20, 30, 40, 50)
fact((t[1:4], t[::-1], t[-2], t.index(40)) == ((20, 30, 40), (50, 40, 30, 20, 10), 40, 3))   # Q5
fact(t[::2] == (10, 30, 50))                                                        # Q14
A, B = {1, 2, 3, 4}, {3, 4, 5, 6}                                                  # Q8
fact((A | B, A & B, A - B, B - A, A ^ B) == ({1, 2, 3, 4, 5, 6}, {3, 4}, {1, 2}, {5, 6}, {1, 2, 5, 6}))
fact(A.union([5, 6]) == {1, 2, 3, 4, 5, 6})
temps = (18, 21, 24, 23, 19, 24, 20)                                               # Q14
fact((len(temps), max(temps), min(temps), sum(temps)) == (7, 24, 18, 149))
fact(sorted(temps) == [18, 19, 20, 21, 23, 24, 24] and temps.count(24) == 2 and temps.index(24) == 2)
fact(tuple(range(3)) == (0, 1, 2))
# Q13 prose
fact(85 + 90 + 78 == 253 and round(253 / 300 * 100, 2) == 84.33)
fact(40 + 35 + 52 == 127 and round(127 / 3, 2) == 42.33 and 30 + 28 + 45 == 103 and round(103 / 3, 2) == 34.33)
# Q15 prose
fact(1 * 120 + 3 * 150 == 570 and 2 * 150 + 3 * 30 == 390 and 1 * 150 == 150)

# error messages quoted in prose (outside >>> sessions)
for src, msg in (("{}.add(1)", "AttributeError"),
                 ("{'a': 1}['b']", "KeyError"),
                 ("(1, 2).sort()", "AttributeError")):
    try:
        eval(src)
        raise AssertionError(src)
    except Exception as e:
        fact(type(e).__name__ == msg, src)

# Version note after the set example: the 3.14+ message it quotes is real
must("On Python 3.14 and newer, the message is longer, for example "
     "`TypeError: cannot use 'tuple' as a set element (unhashable type: 'list')`; "
     "the list inside the tuple is still the problem.")
try:
    {([1, 2], 3)}
    raise AssertionError("expected TypeError")
except TypeError as e:
    fact(str(e) in ("unhashable type: 'list'", "cannot use 'tuple' as a set element (unhashable type: 'list')")
         and (sys.version_info < (3, 14)) == (str(e) == "unhashable type: 'list'"), str(e))

print(f"unit-06.verify.py: all checks passed {checked}")
