"""Verify every code example and printed output in Unit 4 notes.

Code is extracted from unit-04.md itself, so the notes and this script cannot
drift apart (same approach as unit-01.verify.py):

* every block containing a `>>>` session is replayed in a fresh interactive
  console and its output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version);
* every Python script block that is followed directly by a `text` block is
  run, and its real output compared with that block. Scripts that call
  input() are fed the values in STDIN below through stdin, and the typed value
  is echoed, as a terminal would show it. One text block may hold several
  sample runs separated by a blank line (one stdin entry per run);
* scripts that stop with an error (SyntaxError, IndentationError...) are
  compared on the output before the error and on the error's last line;
* the deliberate infinite loop ("never stops") is run, interrupted with
  Ctrl+C (SIGINT), and checked for repeated output and KeyboardInterrupt;
* every other Python block must at least compile;
* trace tables, error messages quoted in prose and other claims are
  recomputed below and checked against the text.
"""
import code
import contextlib
import io
import re
import signal
import subprocess
import sys
import tempfile
import textwrap
import time
import warnings
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-04.md").read_text()
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m.group(1), textwrap.dedent(m.group(2)), m.start(), m.end()) for m in FENCE.finditer(md)]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script": 0, "error": 0, "compile": 0, "forever": 0}

# Values typed by the user in each sample run (one string per run).
STDIN = {
    "even_odd.py": ["17\n", "24\n"],
    "grade.py": ["72\n", "35\n"],
    "largest.py": ["12\n45\n30\n"],
    "leap.py": ["2024\n", "1900\n", "2000\n"],
    "digit_sum.py": ["4725\n"],
    "sales.py": ["180\n250\n90\n0\n"],
    "valid_marks.py": ["120\n-5\n85\n"],
    "table.py": ["7\n"],
    "factorial.py": ["5\n"],
    "fibonacci.py": ["10\n"],
    "shop_bill.py": ["150\n60\n0\n"],
    "marks_total.py": ["70\n105\n88\n60\n"],
    "prime.py": ["21\n", "13\n"],
    "cinema.py": ["65\n"],
    "leap2.py": ["1900\n", "2024\n"],
    "average.py": ["12\n7\n20\n0\n"],
    "q16.py": ["15\n", "7\n"],
    "momo_bill.py": ["2\n3\n5\n1\n2\n0\n"],
}
used_stdin = set()

# Runs a script with input() echoing the typed value, like a terminal does.
WRAPPER = (
    "import builtins, runpy, sys\n"
    "_orig = builtins.input\n"
    "def _echo(prompt=''):\n"
    "    s = _orig(prompt)\n"
    "    print(s)\n"
    "    return s\n"
    "builtins.input = _echo\n"
    "runpy.run_path(sys.argv[1], run_name='__main__')\n"
)


def norm(s):
    """Ignore trailing spaces on each line and trailing blank lines."""
    return "\n".join(line.rstrip() for line in s.rstrip("\n").splitlines())


def script_name(src):
    m = re.match(r"#\s*(\w+\.py)", src)
    return m.group(1) if m else "snippet.py"


def run_script(src, stdin_text=None):
    name = script_name(src)
    f = TMP / name
    f.write_text(src)
    if stdin_text is None:
        r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP, timeout=20)
    else:
        r = subprocess.run([PY, "-c", WRAPPER, str(f)], input=stdin_text,
                           capture_output=True, text=True, cwd=TMP, timeout=20)
    return r.stdout, r.stderr, r.returncode


def last_line(s):
    lines = [l for l in s.rstrip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


ERROR_LINE = re.compile(r"^(\w+Error|KeyboardInterrupt)\b")


# ---------- 1. Replay every >>> session -------------------------------------
def replay(session):
    console = code.InteractiveConsole({"__name__": "__main__"})
    pairs = []
    lines = session.rstrip("\n").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not (line.startswith(">>>") or line.startswith("...")):
            raise AssertionError(f"unexpected line in session: {line!r}")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            console.push(line[4:])
        i += 1
        exp = []
        while i < len(lines) and not (lines[i].startswith(">>>") or lines[i].startswith("...")):
            exp.append(lines[i])
            i += 1
        if out.getvalue() or exp:
            pairs.append(("\n".join(exp), out.getvalue()))
    return pairs


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    if exp.startswith("Traceback") or exp.startswith("  File"):
        return last_line(exp) == last_line(act)
    return norm(exp) == norm(act)


for lang, body, _, _ in blocks:
    if lang == "python" and ">>> " in body:
        for exp, act in replay(body):
            assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
        checked["repl"] += 1


# ---------- 2. Script blocks -------------------------------------------------
def output_block(k):
    """The text block right after block k, if only blank lines or an 'Output'/
    'Sample run' line separate them."""
    if k + 1 >= len(blocks):
        return None
    lang, body, start, _ = blocks[k + 1]
    gap = md[blocks[k][3]:start]
    if lang == "text" and re.fullmatch(r"\s*((Output|Sample runs?)[^\n]*:\s*)?", gap):
        return body
    return None


for k, (lang, body, start, end) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    name = script_name(body)

    if "never stops" in body:  # forever.py: run, press Ctrl+C, check
        expected = blocks[k + 1][1]
        f = TMP / name
        f.write_text(body)
        with open(TMP / "forever.out", "w") as so, open(TMP / "forever.err", "w") as se:
            p = subprocess.Popen([PY, str(f)], stdout=so, stderr=se)
            time.sleep(0.5)
            p.send_signal(signal.SIGINT)
            p.wait(timeout=10)
        out = (TMP / "forever.out").read_text()
        err = (TMP / "forever.err").read_text()
        shown = expected.split("...")[0].split()
        assert out.split()[:len(shown)] == shown and len(out.split()) > 1000, "forever.py output"
        assert last_line(err) == last_line(expected) == "KeyboardInterrupt", err[-200:]
        checked["forever"] += 1
        continue

    expected = output_block(k)
    if expected is None:
        compile(body, name, "exec")
        checked["compile"] += 1
        continue

    if "input(" in body:
        runs = STDIN[name]
        used_stdin.add(name)
        real = []
        for s in runs:
            out, err, rc = run_script(body, s)
            assert rc == 0, f"{name}: {err}"
            real.append(out)
        # each typed value must be visible in the notes' sample run
        actual = "\n\n".join(norm(o) for o in real)
        assert norm(expected) == actual, f"{name} mismatch:\n--- notes ---\n{expected}\n--- real ---\n{actual}"
        checked["script"] += 1
        continue

    out, err, rc = run_script(body)
    if ERROR_LINE.match(last_line(expected)):
        assert rc != 0, f"{name}: expected an error"
        before = expected.split("Traceback")[0].split('  File "')[0]
        assert norm(out) == norm(before), f"{name}: output before error differs"
        assert last_line(err) == last_line(expected), f"{name}: {last_line(err)!r}"
        checked["error"] += 1
        continue
    assert rc == 0, f"{name}: {err}"
    assert norm(out) == norm(expected), f"{name} mismatch:\n--- notes ---\n{expected}\n--- real ---\n{out}"
    checked["script"] += 1

unused = set(STDIN) - used_stdin
assert not unused, f"STDIN entries with no matching script: {unused}"


# ---------- 3. Trace tables --------------------------------------------------
def row(*cells):
    return "| " + " | ".join(str(c) for c in cells) + " |"


def need(text):
    assert text in md, f"not found in notes: {text}"


# 4.2 sum_n.py trace (n = 4)
i, total = 1, 0
p = 0
while i <= 4:
    p += 1
    start = i
    total += i
    i += 1
    need(row(p, start, True, total, i))
need(row("end", i, False, total, i))
assert total == 10


def digit_rows(num, reverse=False):
    acc, p, rows = 0, 0, []
    while num > 0:
        p += 1
        d = num % 10
        acc = acc * 10 + d if reverse else acc + d
        rows.append(row(p, num, d, acc, num // 10))
        num //= 10
    return rows, acc


# 4.2 example: sum of digits of 4725; Q12: 506; try: reverse 472
for n, rev, result in ((4725, False, 18), (506, False, 11), (472, True, 274)):
    rows, acc = digit_rows(n, rev)
    assert acc == result
    for r in rows:
        need(r)

# 4.2 factorial trace
fact = 1
for i in range(1, 6):
    fact *= i
    need(row(i, fact))
assert fact == 120

# 4.2 triangle trace and Q15 trace
for i in range(1, 5):
    need(row(i, ", ".join(str(j) for j in range(i)), i))
    need(row(i, ", ".join(str(j) for j in range(1, i + 1)), " ".join(str(j) for j in range(1, i + 1))))
assert sum(range(1, 5)) == 10

# Q16 traces: 15 breaks at d = 3; 7 has remainders 1, 1, 3, 2, 1
need(row(2, 15 % 2, "try next d"))
need(row(3, 15 % 3, 'print "not prime", break'))
for d in range(2, 7):
    assert 7 % d != 0
    need(row(d, 7 % d, "try next d"))

# 4.2 range table
for call, nums in (("range(5)", range(5)), ("range(1, 6)", range(1, 6)),
                   ("range(2, 11, 2)", range(2, 11, 2)), ("range(10, 0, -3)", range(10, 0, -3))):
    need(row(f"`{call}`", " ".join(map(str, nums)), len(nums)))
need(row("`range(10, 0, -1)`", "10 9 8 ... 1", len(range(10, 0, -1))))


# ---------- 4. Claims in prose, checks and answers ---------------------------
def compile_error(src):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            compile(src, "f.py", "exec")
    except SyntaxError as e:
        return f"{type(e).__name__}: {e.msg}"
    raise AssertionError("expected an error")


# 4.1: = instead of ==
need("Writing `if n % 2 = 0:` gives `" + compile_error("n = 4\nif n % 2 = 0:\n    print(n)\n") + "`")
# 4.3: empty if block (plan.py without pass)
plan = next(b for l, b, _, _ in blocks if b.startswith("# plan.py"))
err = compile_error(plan.replace("    pass            # certificate printing will be written later\n", ""))
# check the exact sentence in 4.3, not just any occurrence of the message
need("Without `pass`, the `if` block is empty and Python reports `" + err + "`")
# 4.3: return outside a function
need("outside one, Python reports `" + compile_error("return 5\n") + "`")
# 4.3 misconception: assert with brackets is always true, and Python warns
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    compile('x = -1\nassert(x > 0, "x must be positive")\n', "f.py", "exec")
assert any(str(x.message) == "assertion is always true, perhaps remove parentheses?" for x in w)
need("SyntaxWarning: assertion is always true, perhaps remove parentheses?")
# 4.3: python -O removes assert
r = subprocess.run([PY, "-O", "-c", "assert False, 'x'\nprint('ran')"], capture_output=True, text=True)
assert r.returncode == 0 and r.stdout == "ran\n"
# 4.3: a function without return gives None
def greet(name):
    print("Namaste,", name)
with contextlib.redirect_stdout(io.StringIO()):
    assert greet("Sita") is None

# 4.1 discount.py with bill = 800
disc = next(b for l, b, _, _ in blocks if b.startswith("# discount.py"))
out, _, _ = run_script(disc.replace("bill = 1250", "bill = 800"))
assert out == "Amount to pay: Rs 800\n"
need("the output is only `Amount to pay: Rs 800`")
# 4.1 misconception: wrong ladder order gives D for 92; elif version prints only A
m = 92
assert ("D" if m >= 40 else "A" if m >= 80 else "") == "D"
two_ifs = next(b for l, b, _, _ in blocks if b.startswith("# two_ifs.py"))
out, _, _ = run_script(two_ifs.replace("if marks >= 65", "elif marks >= 65"))
assert out == "A\n"
# 4.1 leap year: ladder and one-line condition agree for all years 1..3000
for y in range(1, 3001):
    ladder = True if y % 400 == 0 else False if y % 100 == 0 else y % 4 == 0
    assert ladder == ((y % 4 == 0 and y % 100 != 0) or y % 400 == 0)
# 4.1 check 1: x = 7 prints only A
x = 7
assert ["A" if x > 5 else "B" if x > 3 else "C"] == ["A"]
# 4.2 check 1
assert list(range(3, 15, 4)) == [3, 7, 11]
# 4.2: vowels in Kathmandu, letters in Kathmandu, "ab" * 3
assert sum(ch in "aeiouAEIOU" for ch in "Kathmandu") == 3 and len("Kathmandu") == 9
assert "ab" * 3 == "ababab"
# 4.2: factorial loop gives 1 for n = 0
f = 1
for i in range(1, 0 + 1):
    f *= i
assert f == 1
# 4.3 check 1: continue -> 1 3 5; break -> 1
assert [n for n in range(1, 6) if n % 2 != 0] == [1, 3, 5]
out = []
for n in range(1, 6):
    if n % 2 == 0:
        break
    out.append(n)
assert out == [1]
# 4.3 prime example: 21 first divisible by 3; range(2, 2) is empty (2 is prime)
assert min(d for d in range(2, 21) if 21 % d == 0) == 3 and list(range(2, 2)) == []
# Before you start
assert (17 % 5, 17 // 5) == (2, 3) and (5 > 3 and 2 > 4) is False
# Q3 and Q8
assert list(range(10, 0, -3)) == [10, 7, 4, 1]
for n in range(50):
    assert (n & 1 == 0) == (n % 2 == 0)
# Q17 arithmetic: 3 x 220 + 2 x 180 = 1020, 10% = 102, pay 918
assert 3 * 220 + 2 * 180 == 1020 and 1020 // 10 == 102 and 1020 - 102 == 918
# Q13: average of 12, 7, 20
assert (12 + 7 + 20) / 3 == 13.0
# Q11 inline while example: 4725 -> 18; Q16 inner body runs 10 times
assert sum(int(c) for c in "4725") == 18

print(f"unit-04.verify.py: all checks passed {checked}")
