"""Verify every code example and printed result in Unit 3 notes.

Code is extracted from unit-03.md itself, so the notes and this script cannot
drift apart:

* every block containing a `>>>` session is replayed in a fresh interactive
  console and its output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version);
* every stand-alone Python script followed by a `text` block is run and its
  output compared with that block; for scripts that call input(), the value
  the user types is read from the notes' output and echoed, as a terminal does;
* every hand-worked binary block ("12 & 10  =  1 0 0 0  =  8") is recomputed;
* every operator table (example -> result, compound assignment, truth table)
  is recomputed row by row;
* the numbers stated in prose, try answers, check answers and practice answers
  are asserted below, one block per example or question.
"""
import code
import contextlib
import io
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-03.md").read_text()
matches = list(re.finditer(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M))
blocks = [(m.group(1), textwrap.dedent(m.group(2))) for m in matches]
# the prose between block k and block k+1 (an output block must follow its script closely)
gaps = [md[matches[k].end():matches[k + 1].start()] if k + 1 < len(matches) else "" for k in range(len(matches))]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script": 0, "bits": 0, "table_rows": 0}
text_done = set()


def must(fragment):
    """The notes must state this exact text."""
    assert fragment in md, f"not found in notes: {fragment!r}"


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


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    first = exp.splitlines()[0] if exp else ""
    if first.startswith("Traceback"):
        return exp.splitlines()[-1] == act.splitlines()[-1]
    return exp == act


for lang, body in blocks:
    if ">>> " not in body:
        continue
    for exp, act in replay(body):
        assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
    checked["repl"] += 1

# ---------- 2. Scripts followed by their output -----------------------------
PRELUDE = """import builtins
_answers = iter({answers!r})
def _input(prompt=""):
    value = next(_answers)
    print(prompt + value)      # a terminal shows the prompt and what was typed
    return value
builtins.input = _input
"""

for k, (lang, body) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    nxt_lang, nxt = blocks[k + 1] if k + 1 < len(blocks) else ("", "")
    if nxt_lang != "text" or len(gaps[k].strip()) > 60:
        # only the buggy program in Q14 has no output block; checked in section 5
        assert "count =+ 1" in body, f"python block with no output:\n{body}"
        continue
    answers = []
    for prompt in re.findall(r'input\("([^"]*)"\)', body):
        line = next(l for l in nxt.splitlines() if l.startswith(prompt))
        answers.append(line[len(prompt):])
    src = (PRELUDE.format(answers=answers) if answers else "") + body
    f = TMP / "snippet.py"
    f.write_text(src)
    r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP)
    assert r.returncode == 0, r.stderr
    assert r.stdout == nxt, f"script output mismatch:\n{body}\n--- notes ---\n{nxt}\n--- real ---\n{r.stdout}"
    checked["script"] += 1
    text_done.add(k + 1)

# ---------- 3. Hand-worked binary columns ------------------------------------
BITLINE = re.compile(r"^\s*(.+?)\s+=\s+([01](?: [01])*)(?:\s+=\s+(-?\d+))?\s*$")
for k, (lang, body) in enumerate(blocks):
    if lang != "text" or k in text_done:
        continue
    for line in body.strip("\n").splitlines():
        m = BITLINE.match(line)
        assert m, f"unchecked line in text block: {line!r}"
        expr, bits, dec = m.groups()
        value = eval(expr)
        raw = bits.replace(" ", "")
        if value < 0:
            # negative result: the bits are 8-bit two's complement
            assert len(raw) == 8 and int(raw, 2) == value % 256, line
        else:
            assert int(raw, 2) == value, line
        if dec is not None:
            assert int(dec) == value, line
        checked["bits"] += 1
    text_done.add(k)
assert text_done == {k for k, (l, _) in enumerate(blocks) if l == "text"}

# ---------- 4. Operator tables ----------------------------------------------
cell = r"`([^`]+)`"
# op | name | example | result   (3.1 arithmetic, 3.4 relational, Q8)
for ex, res in re.findall(rf"^\| `[^`]+` \| [^|`]+ \| {cell} \| {cell} \|$", md, re.M):
    assert repr(eval(ex)) == res, (ex, res)
    checked["table_rows"] += 1
# compound assignment: | op | x op= 3 | x = x op 3 |
for short, long_ in re.findall(rf"^\| `[^|]*?` \| {cell} \| {cell} \|$", md, re.M):
    if not short.startswith("x "):
        continue
    for start in (10, 7, -9):
        a, b = {"x": start}, {"x": start}
        exec(short, a)
        exec(long_, b)
        assert a["x"] == b["x"], (short, long_)
    checked["table_rows"] += 1
# truth tables
for row in re.findall(r"^\| `(True|False)` \| `(True|False)` \|(.*)$", md, re.M):
    A, B = row[0] == "True", row[1] == "True"
    rest = re.findall(r"`(True|False)`", row[2])
    want = [A and B, A or B, not A][: len(rest)]
    assert [x == "True" for x in rest] == want, row
    checked["table_rows"] += 1
# arithmetic table also shown as text
must("| `**` | exponent (power) | `17 ** 2` | `289` |")

# ---------- 5. Prose, examples, try/check answers and practice answers ------
# 3.1 type rules and floor/mod rule
assert isinstance(10 / 2, float) and 7.5 // 2 == 3.0 and 2 ** -1 == 0.5
for a, b in ((17, 5), (-7, 2), (7, -2), (-9, 4), (23, 4), (3725, 3600)):
    assert (a // b) * b + a % b == a
assert int(-3.5) == -3 and 7 // 2 == 3
# 3.1 journey example check: 6 * 60 + 55
assert 6 * 60 + 55 == 415
# 3.1 check answers
assert (23 // 4, 23 % 4, 23 / 4) == (5, 3, 5.75); must("`5 3 5.75`")
assert -9 / 4 == -2.25 and -9 // 4 == -3 and -9 % 4 == 3
assert "90" * 2 == "9090" and int("90") * 2 == 180
# 3.1 try: 3725 seconds
assert (3725 // 3600, 3725 % 3600, 125 // 60, 125 % 60) == (1, 125, 2, 5)
assert 3600 + 2 * 60 + 5 == 3725
# 3.2 example: step by step, and Figure 3.4
assert 4 ** 2 == 16 and 3 * 16 == 48 and 48 // 5 == 9 and 2 + 9 - 1 == 10
assert 2 + 3 * 4 ** 2 // 5 - 1 == 10
must('P["4 ** 2 = 16"]'); must('S["11 - 1 = 10"]')
assert 2 + 3 * 4 == 14 and (2 + 3) * 4 == 20
assert 8 / (2 * 4) == 1.0 and 8 / 2 * 4 == 16.0
# 3.2 average example
assert 255 / 3 == 85.0 and 78 + 85 + 92 == 255
# 3.2 try
assert 3 ** 0 == 1 and 20 - 6 // 4 * 3 + 2 ** 3 ** 0 == 19
assert 6 // 4 == 1 and 20 - 3 + 2 == 19
# 3.2 check answers
assert 10 - 4 % 3 * 2 ** 2 == 6
assert -3 ** 2 == -9 and (-3) ** 2 == 9
assert 100 / 10 * 2 == 20.0 and 100 / (10 * 2) == 5.0
# 3.3 binary of 12, misconception 2 ^ 3
assert 0b1100 == 12 and 2 ^ 3 == 1 and 2 ** 3 == 8
assert 12 << 2 == 12 * 2 ** 2 and 12 >> 2 == 12 // 2 ** 2 and -13 >> 1 == -13 // 2
for x in (0, 5, 12, 20, -5, 9, 6):
    assert ~x == -(x + 1)
# 3.3 two's complement working for ~12 (and ~6 in Q10)
assert -128 + 64 + 32 + 16 + 2 + 1 == -13 == ~12 and format(~12 % 256, "08b") == "11110011"
assert -128 + 64 + 32 + 16 + 8 + 1 == -7 == ~6 and format(~6 % 256, "08b") == "11111001"
must("`00000110` becomes `11111001`")
# 3.2 unary minus binds tighter than //
assert -7 // 2 == (-7) // 2 == -4 and -(7 // 2) == -3
# 3.3 example: lights
state = 0b1010
assert state | 1 == 0b1011 and state & 0b0100 == 0 and state & 0b1000 == 8 and state ^ 0b10 == 0b1000
# 3.3 check answers
assert (6 & 3, 6 | 3, 6 ^ 3) == (2, 7, 5)
assert ~20 == -21 and 5 << 3 == 40 == 5 * 2 ** 3 and 0b101000 == 40
# 3.3 try
a, b = 9, 5
assert (a & b, a | b, a ^ b, ~a, a << 1, a >> 1) == (1, 13, 12, -10, 18, 4)
assert bin(a << 1) == "0b10010" and bin(a >> 1) == "0b100" and bin(a ^ b) == "0b1100"
# 3.4 savings trace
assert [500, 500 + 200, 700 - 150, 550 * 2, 1100 // 3] == [500, 700, 550, 1100, 366]
must("Trace: 500 → 700 → 550 → 1100 → 1100 // 3 = 366.")
# 3.4 float equality
assert 0.1 + 0.2 != 0.3 and repr(0.1 + 0.2) == "0.30000000000000004"
# 3.4 strings
assert ord("1") == 49 and ord("9") == 57 and "Ram" + "Hari" == "RamHari"
assert ("mo" in "momo") is True
must('`"mo" in "momo"` is `True`')
# 3.1 / 3.4 error messages quoted in prose
for src, msg in (("10 / 0", "ZeroDivisionError: division by zero"),
                 ('"5" < 5', "TypeError: '<' not supported between instances of 'str' and 'int'")):
    try:
        eval(src)
        raise AssertionError(src)
    except Exception as e:
        assert f"{type(e).__name__}: {e}" == msg
        must(f"`{msg}`")
assert ("5" == 5) is False
# 3.4 x =+ 5 stores 5
x = 10
x = +5
assert x == 5
# 3.4 scholarship example
gpa, income, player = 3.8, 620000, True
assert (gpa >= 3.6) is True and (income < 500000) is False
assert (gpa >= 3.6 and income < 500000 or player) is True
# 3.4 truthiness: falsy values listed
for v in (False, 0, 0.0, "", None):
    assert not v
for v in (7, " ", "0"):
    assert v
# 3.4 try
x, y, name = 7, 0, ""
assert (x > 5 and y) == 0 and (not y) is True and (name or "Guest") == "Guest"
assert (x % 2 == 1 or x / y > 1) is True and (3 < x <= 7) is True
# 3.4 check 3: short-circuit with count 0
count, total = 0, 999
assert (count != 0 and total / count > 50) is False

# Practice answers
assert (17 // 5, 17 % 5, 17 / 5) == (3, 2, 3.4); must("**Q2.** `3 2 3.4`")    # Q2
assert (-7 // 2, -7 % 2) == (-4, 1)                                           # Q4
assert 2 ** 3 ** 2 == 512 and (2 ** 3) ** 2 == 64 and 2 ** 9 == 512           # Q5
assert ~12 == -13 and 12 >> 2 == 3                                            # Q6
# Q9
assert 5 + 2 * 3 ** 2 // 4 % 5 - 1 == 8
assert 2 * 9 == 18 and 18 // 4 == 4 and 4 % 5 == 4 and 5 + 4 - 1 == 8
# Q10 (binary block checked in section 3)
assert (6 & 3, 6 | 3, 6 ^ 3, ~6, 6 << 1, 6 >> 1) == (2, 7, 5, -7, 12, 3)
assert bin(6 << 1) == "0b1100" and bin(6 >> 1) == "0b11"
# Q11 (script checked in section 2)
assert 1234 % 100 == 34 and 34 // 10 == 3 and 12 * 100 + 3 * 10 + 4 == 1234
# Q12
marks = 72
assert 60 <= marks < 80 and "apple" < "banana" and "Zebra" < "apple" and "ram" < "ramesh" and "10" < "9"
assert (3 and 5) == 5 and bool("0") is True
# Q13
assert -3 ** 2 + 18 / 3 * 2 == 3.0 and 18 / 3 == 6.0 and 6.0 * 2 == 12.0
assert (4 > 2 and 3 + 2 == 5 or not True) is True
assert 7 & 3 == 3 and 8 ^ 2 == 10 and 3 | 10 == 11 and (7 & 3 | 8 ^ 2) == 11
assert bin(8 ^ 2) == "0b1010" and bin(3 | 10) == "0b1011"
# Q14: run the buggy lines and their fixes
q14 = next(b for l, b in blocks if l == "python" and "count =+ 1" in b)
env = {"input": lambda prompt="": "3", "count": 4}
exec(q14, env)
assert env["total"] == "3" * 180 and env["count"] == 1
assert env["average"] == 400.0 and 300 / 3 == 100.0 and env["discount"] == 1
assert int("3") * 180 == 540 and (100 + 200 + 300) / 3 == 200.0 and 4 + 1 == 5

print(f"unit-03.verify.py: all checks passed {checked}")
