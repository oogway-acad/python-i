"""Verify every code example and printed output in Unit 5 notes.

Code is extracted from unit-05.md itself (same approach as unit-01.verify.py),
so the notes and this script cannot drift apart:

* every block containing a `>>>` session is replayed in a fresh interactive
  console and each output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version and
  between the real REPL and code.InteractiveConsole);
* every stand-alone ```python block is run as a script; it must exit 0, and if
  a ```text block follows it directly (only blank lines between), the output
  must equal that block exactly;
* numbers stated in prose, check answers, "Your turn" answers and practice
  answers are recomputed in section 3 below.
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
md = (HERE / "unit-05.md").read_text()
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m.group(1), textwrap.dedent(m.group(2)), m.start(), m.end()) for m in FENCE.finditer(md)]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script+output": 0, "script-only": 0, "prose": 0}


def run_script(src, name="snippet.py"):
    f = TMP / name
    f.write_text(src)
    r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP, timeout=60)
    return r.stdout, r.stderr, r.returncode


def script_output(src):
    out, err, rc = run_script(src)
    assert rc == 0, err
    return out


# ---------- 1. Replay every >>> session -------------------------------------
def replay(session):
    """Return list of (expected, actual) output chunks for a >>> session."""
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
    if first.startswith("Traceback") or first.startswith("  File"):
        return bool(act) and exp.splitlines()[-1] == act.splitlines()[-1]
    return exp == act


for lang, body, _, _ in blocks:
    if ">>> " not in body:
        continue
    for exp, act in replay(body):
        assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
    checked["repl"] += 1

# ---------- 2. Every stand-alone python block --------------------------------
for k, (lang, body, start, end) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    out, err, rc = run_script(body)
    assert rc == 0, f"script failed:\n{body}\n{err}"
    nxt = blocks[k + 1] if k + 1 < len(blocks) else None
    if nxt and nxt[0] == "text" and md[end:nxt[2]].strip() == "":
        assert out == nxt[1], f"script output mismatch:\n{body}\n--- notes ---\n{nxt[1]}\n--- real ---\n{out}"
        checked["script+output"] += 1
    else:
        checked["script-only"] += 1


# ---------- 3. Claims in prose, check answers, try answers, practice ---------
def p(*claims):
    for c in claims:
        assert c
        checked["prose"] += 1


def inmd(*snippets):
    for s in snippets:
        assert s in md, f"not found in notes: {s!r}"


# Before you start
p(list(range(2, 11, 4)) == [2, 6, 10], 5728 % 10 == 8, 5728 // 10 == 572)

# 5.1 Figure 5.2 and example hand checks
p(3 * 180 == 540, 20 * 4 + 30 * 7 == 290)
# 5.1 check Q2: a function with no return gives None
ns = {}
exec("def f():\n    x = 5\n", ns)
p(ns["f"]() is None)
# 5.1 Your turn
p(12 * 10 == 120)

# 5.2 Hari's hand check; check Q2
p(55 + 62 + 48 == 165, round(165 / 300 * 100, 2) == 55.0)
exec("def g():\n    return 5, 10\n", ns)
p(ns["g"]() == (5, 10))

# 5.3 bus fare rule and tea order; Your turn
p(round((20 + 2 * 10) * 0.55) == 22, 2 * 40 == 80)
p(5000 * 10 * 1 / 100 == 500.0, 5000 * 10 * 3 / 100 == 1500.0, 5000 * 8 * 2 / 100 == 800.0)
# 5.3 check Q2: default before non-default is a SyntaxError
for bad in ("def f(a=1, b):\n    pass\n", "def bus_fare(student=False, km):\n    pass\n"):
    try:
        compile(bad, "<x>", "exec")
        raise AssertionError("expected SyntaxError")
    except SyntaxError:
        checked["prose"] += 1
compile("def f(a, b=1):\n    pass\n", "<x>", "exec")

# 5.4 try (the block inside the try callout has no output block): prints 140
try_src = 'total = 100\n\ndef add_bonus():\n    global total\n    total = total + 20\n\nadd_bonus()\nadd_bonus()\nprint(total)\n'
inmd(try_src)
p(script_output(try_src) == "140\n")
# 5.4 example: 1000 * 8 / 100
p(1000 * 8 / 100 == 80.0)
# 5.4 check Q3: a global named len shadows the built-in
out, err, rc = run_script('len = 5\nlen("abc")\n')
p(rc != 0, "TypeError: 'int' object is not callable" in err)
inmd("'int' object is not callable")

# 5.5 factorial values, Fibonacci, sum of digits, power trace
import math
p(math.factorial(4) == 24, math.factorial(3) == 6, 5 + 7 + 2 + 8 == 22, 2 ** 3 == 8)
p(sys.getrecursionlimit() == 1000)
# Figure 5.7: fib(2) computed twice, fib(1) three times in fib(4)
calls = {}
def fib(n):
    calls[n] = calls.get(n, 0) + 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)
fib(4)
p(calls[2] == 2, calls[1] == 3, calls[0] == 2)
# 5.5: recursive factorial(5000) fails with the default limit, a loop does not
out, err, rc = run_script(
    "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n - 1)\nfactorial(5000)\n")
p(rc != 0, "RecursionError" in err)
# check Q2: f(n) = n * f(n-1) with no base case
out, err, rc = run_script("def f(n):\n    return n * f(n - 1)\nf(5)\n")
p("RecursionError: maximum recursion depth exceeded" in err)

# 5.6 check answers, Figure 5.8
double = lambda x: 2 * x
p(double(7) == 14)
p(list(map(lambda m: m + 5, [45, 32, 78])) == [50, 37, 83])
p(list(filter(lambda m: m >= 40, [45, 32, 78])) == [45, 78])
p(list(map(lambda m: m + 5, [45, 32])) == [50, 37], list(filter(lambda m: m >= 40, [45, 32])) == [45])



# 5.7 check answers, temperature hand check, Your turn
p(list("Nepal") == ['N', 'e', 'p', 'a', 'l'], [0] * 3 == [0, 0, 0])
p([n for n in range(1, 10) if n % 2 == 1] == [1, 3, 5, 7, 9] == list(range(1, 10, 2)))
p((41 - 32) * 5 / 9 == 5.0)

# 5.8 index table, check answers, Your turn
days = ["Sun", "Mon", "Tue", "Wed", "Thu"]
p([days[i] for i in range(-5, 0)] == days)
x = [1, 2]; y = x; y[0] = 5
p(x == [5, 2])
queue = ["Asha", "Bikash", "Chandra", "Dipa", "Esha"]
p(queue[-1] == "Esha", queue[2] == "Chandra")
try:
    queue[5]
    raise AssertionError
except IndexError as e:
    p(str(e) == "list index out of range")
try:
    exec('s = "momo"\ns[0] = "M"\n')
    raise AssertionError
except TypeError:
    checked["prose"] += 1
lst8 = list(range(8))
p(lst8[-8] == lst8[0])

# 5.9 slice table, check answers, Your turn, weekly total
nums = [10, 20, 30, 40, 50, 60]
p(nums[2:5] == [30, 40, 50], nums[:2] == [10, 20], nums[4:] == [50, 60], nums[-3:] == [40, 50, 60],
  nums[::2] == [10, 30, 50], nums[::-1] == [60, 50, 40, 30, 20, 10], nums[:] == nums)
p(all(nums[:k] + nums[k:] == nums for k in range(8)))
x = [5, 10, 15, 20, 25]
p(x[1:3] == [10, 15], x[::-2] == [25, 15, 5], x[10:] == [])
roll = [101, 102, 103, 104, 105, 106, 107, 108]
p(roll[:4] == [101, 102, 103, 104], roll[-4:] == roll[4:] == [105, 106, 107, 108],
  roll[1::2] == [102, 104, 106, 108], roll[::-1] == [108, 107, 106, 105, 104, 103, 102, 101])
p(42 + 39 + 51 + 48 + 61 + 55 + 70 == 366)

# 5.10 table, example hand check, Your turn, check answers
t = [3, 1, 2]
p(len(t) == 3, max(t) == 3, min(t) == 1, sum(t) == 6, sorted(t) == [1, 2, 3], list(t) == t,
  any(t) and all(t), list(enumerate(t)) == [(0, 3), (1, 1), (2, 2)], list(reversed(t)) == [2, 1, 3])
p(14 + 18 + 7 + 12 + 20 + 9 + 16 + 11 == 107, 107 / 8 == 13.375, round(107 / 8, 2) == 13.38)
rain = [0, 12, 5, 0, 30, 8, 0]
p(sum(rain) == 55, max(rain) == 30, round(sum(rain) / len(rain), 2) == 7.86, all(rain) is False)
p(any([m < 40 for m in [56, 38]]) is True, all([m >= 40 for m in [56, 38]]) is False)
try:
    sum([]) / len([])
    raise AssertionError
except ZeroDivisionError:
    checked["prose"] += 1

# 5.11 Figure 5.12, check answers
a = [1, 2]; a.append([3, 4]); b = [1, 2]; b.extend([3, 4])
p(a == [1, 2, [3, 4]] and len(a) == 3, b == [1, 2, 3, 4] and len(b) == 4)
q = ["Asha", "Dipa"]; last = q.pop()
p(last == "Dipa", q == ["Asha"])

# Practice answers not covered by an adjacent output block
cube = lambda x: x ** 3
p(cube(3) == 27)
x = [10, 20, 30, 40, 50]
p(x[1:4] == [20, 30, 40], x[::-1] == [50, 40, 30, 20, 10], x[-2] == 40, x[::2] == [10, 30, 50])
# Q7: the code in the question gives the output in the answer
q7 = 'def show(n):\n    print(n * 2)\n\nr = show(5)\nprint(r)\n'
inmd(q7, "**Q7.** Output:\n\n```text\n10\nNone\n```")
p(script_output(q7) == "10\nNone\n")
# Q13 prose values
p(list("momo") == ['m', 'o', 'm', 'o'], [n * n for n in range(1, 6)] == [1, 4, 9, 16, 25])
# Q14 and Q15 hand checks
p(72 + 65 + 80 + 58 + 90 == 365, 365 / 500 * 100 == 73.0)
sales = [4200, 3900, 5100, 4800, 6100, 7200, 6600]
p(sum(sales) == 37900, round(37900 / 7, 2) == 5414.29, max(sales) == 7200, sales.index(7200) == 5)

# Review round 2: shallow copy (5.8, Q8), global list changed without `global` (5.4)
students = [["Sita", 78], ["Hari", 91]]
c2 = students.copy(); c2[0][1] = 99
p(students == [["Sita", 99], ["Hari", 91]], c2 is not students, c2[0] is students[0], c2[1] is students[1])
inmd('c2 = students.copy()', 'O2 --> I2')
inmd("`students` becomes `[['Sita', 99], ['Hari', 91]]`")
p(script_output('orders = []\ndef f():\n    orders.append("momo")\nf()\nprint(orders)\n') == "['momo']\n")
inmd('orders.append("momo")')
import copy as _copy
d = _copy.deepcopy([[1, 2]]); p(d == [[1, 2]])

print(f"unit-05.verify.py: all checks passed {checked}")
