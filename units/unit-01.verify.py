"""Verify every code example and printed output in Unit 1 notes.

Code is extracted from unit-01.md itself, so the notes and this script cannot
drift apart:

* every block containing a `>>>` session is replayed in a fresh interactive
  console and its output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version);
* every stand-alone Python script block is run and compared with the `text`
  output block that follows it;
* every shell block (`$ ...` or `C:\\> ...`) is run for real where possible;
* the C Hello World (and a C++ program built around the C++ print line quoted
  in the notes) are compiled and run if gcc/g++ exist.
"""
import code
import contextlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-01.md").read_text()
blocks = re.findall(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M)
# Blocks inside numbered lists may be indented; remove common indentation.
blocks = [(lang, textwrap.dedent(body)) for lang, body in blocks]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script": 0, "shell": 0, "c": 0}


def run_script(src, name="snippet.py"):
    f = TMP / name
    f.write_text(src)
    r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP)
    return r.stdout, r.stderr, r.returncode


# ---------- 1. Replay every >>> session -------------------------------------
def replay(session):
    """Return list of (expected, actual) output chunks for a >>> session."""
    console = code.InteractiveConsole({"__name__": "__main__"})
    pairs, expected, actual_buf = [], [], None
    lines = session.rstrip("\n").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith(">>> ") or line == ">>>" or line.startswith("...") :
            src = line[4:] if len(line) > 3 else ""
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                console.push(src)
            # collect expected output lines until next prompt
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
        # error message: compare only the final line (version-independent)
        return exp.splitlines()[-1] == act.splitlines()[-1]
    return exp == act


for lang, body in blocks:
    if ">>> " not in body or body.lstrip().startswith("$"):
        continue
    for exp, act in replay(body):
        assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
    checked["repl"] += 1

# ---------- 2. Stand-alone scripts followed by their output -----------------
for k, (lang, body) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    nxt_lang, nxt = blocks[k + 1]
    if nxt_lang != "text":
        continue
    if nxt.startswith("$ "):  # hello.py: checked with its shell command below
        continue
    out, err, rc = run_script(body)
    assert rc == 0, err
    assert out == nxt, f"script output mismatch:\n{body}\n--- notes ---\n{nxt}\n--- real ---\n{out}"
    checked["script"] += 1

# ---------- 3. Shell blocks --------------------------------------------------
real_version = subprocess.run([PY, "--version"], capture_output=True, text=True).stdout.strip()
for k, (lang, body) in enumerate(blocks):
    if not (body.startswith("$ ") or body.startswith("C:\\> ")):
        continue
    lines = body.rstrip("\n").splitlines()
    cmd = lines[0].split("> ", 1)[-1] if lines[0].startswith("C:") else lines[0][2:]
    if "--version" in body:
        for ln in lines[1::2]:
            if body.startswith("C:"):  # Windows example: notes show "3.15.x" (bug-fix number left open)
                assert re.fullmatch(r"Python 3\.\d+\.x", ln), ln
                continue
            assert re.fullmatch(r"Python 3\.\d+\.\d+", ln), ln
            if ln != real_version:
                print(f"note: notes show {ln}, this machine has {real_version}")
    elif cmd.startswith("python3 -m pydoc"):
        r = subprocess.run([PY, "-m", "pydoc", cmd.split()[-1]], capture_output=True, text=True,
                           env={"PAGER": "cat", "PATH": "/usr/bin:/bin"})
        assert r.stdout.rstrip() == "\n".join(lines[1:]).rstrip(), r.stdout
    elif cmd.endswith(".py"):
        # the script is the python block just before this one
        prev_lang, prev = blocks[k - 1]
        assert prev_lang == "python" and cmd.split()[-1] in prev
        out, err, rc = run_script(prev, cmd.split()[-1])
        assert rc == 0, err
        assert out.rstrip() == "\n".join(lines[1:]).rstrip(), out
    else:
        raise AssertionError(f"unchecked shell block: {cmd}")
    checked["shell"] += 1

# ---------- 4. C Hello World, and the one-line C++ print statement ----------
cpp_line = 'std::cout << "Hello, World!";'
assert cpp_line in md
cpp_src = "#include <iostream>\n\nint main() {\n    " + cpp_line + "\n    std::cout << std::endl;\n    return 0;\n}\n"
for lang, compiler in (("c", "gcc"), ("cpp", "g++")):
    src = cpp_src if lang == "cpp" else next(b for l, b in blocks if l == lang)
    if shutil.which(compiler) is None:
        print(f"note: {compiler} not found, {lang} example not compiled")
        continue
    f = TMP / f"hello.{lang}"
    f.write_text(src)
    subprocess.run([compiler, str(f), "-o", str(TMP / f"hello_{lang}")], check=True)
    out = subprocess.run([str(TMP / f"hello_{lang}")], capture_output=True, text=True).stdout
    assert out == "Hello, World!\n", out
    checked["c"] += 1
java = next(b for l, b in blocks if l == "java")
assert 'System.out.println("Hello, World!");' in java and "public class Hello" in java
if shutil.which("javac") is None:
    print("note: javac not found, Java example checked by inspection only")

# ---------- 5. Claims stated in prose, try answers and practice answers ------
def script_output(src):
    out, err, rc = run_script(src)
    assert rc == 0, err
    return out

# 1.4 / Q7 / Q14: a bare expression in a script prints nothing
assert script_output("3 * 180\n") == ""
assert script_output("12 * 4500\n") == ""
assert script_output("print(12 * 4500)\n") == "54000\n"
assert "54000" in md
# 1.4 Your turn: minutes.py
mins = 'print("Minutes in a day:", 24 * 60)\nprint("Minutes in a week:", 24 * 60 * 7)\n'
assert 'print("Minutes in a week:", 24 * 60 * 7)' in md
assert script_output(mins) == "Minutes in a day: 1440\nMinutes in a week: 10080\n"
assert "Minutes in a day: 1440\nMinutes in a week: 10080" in md
# 1.4 check Q1 and Q2
assert 10 * 12 == 120 and "ram".upper() == "RAM"
# 1.1 big-picture claims
assert 24 * 7 == 168 and 3 * 180 == 540
# 1.2 Python 3 true division
assert 7 / 2 == 3.5
# 1.2 version comparisons (example, try, check, misconception)
v = lambda s: tuple(int(x) for x in s.split("."))
assert v("3.12") > v("3.9")
assert v("3.9.6") < v("3.10")
assert v("3.13.0") > v("3.8.10")
# 1.2 Python 2 print is a SyntaxError in Python 3 (text block in notes)
try:
    compile('print "Hello"', "<stdin>", "single")
    raise AssertionError("expected SyntaxError")
except SyntaxError as e:
    assert e.msg == "Missing parentheses in call to 'print'. Did you mean print(...)?", e.msg
    assert "SyntaxError: " + e.msg in md
# 1.6 IndentationError text block
try:
    compile('if 5 > 3:\nprint("yes")\n', "<stdin>", "exec")
    raise AssertionError("expected IndentationError")
except IndentationError as e:
    assert "IndentationError: " + e.msg in md, e.msg
# 1.5 round(): halves go to the even choice; help(round) wording quoted
assert round(6.5) == 6 and round(7.5) == 8
assert round.__doc__.startswith("Round a number to a given precision in decimal digits.")
assert "The return value is an integer if ndigits is omitted or None." in round.__doc__
# 1.5 check Q1: dir(math) contains sqrt and pi
import math
assert {"sqrt", "pi"} <= set(dir(math))

# Version note box (outputs are 3.12; newer interactive mode names the input differently)
note = md[md.index('::: {.keyidea title="Error messages on newer Python"}'):]
note = note[:note.index("\n:::\n")]
for part in ('instead of `File "<stdin>"`', '`File "<python-input-0>"`', "Python 3.13 and newer",
             "extra detail in some error messages", "The last line is what matters: the error name and the main message."):
    assert part in note, part
assert md.index("Error messages on newer Python") > md.index("### Interactive mode")
assert md.count("Error messages on newer Python") == 1

print(f"unit-01.verify.py: all checks passed {checked}")
