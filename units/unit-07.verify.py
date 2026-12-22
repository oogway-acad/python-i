"""Verify every code example, printed output and file content in Unit 7 notes.

Code is extracted from unit-07.md itself, so the notes and this script cannot
drift apart (same approach as unit-01/03/04.verify.py). All work happens in
ONE temporary folder, and the blocks are processed in document order, just as
a student working through the notes in one folder would see them:

* a `text` block introduced by "The file `X` contains:" is an INPUT file: it
  is written to the temporary folder exactly as shown (the student types it);
* a `text` block introduced by "Now `X` contains:" is a RESULT: the real file
  in the folder must match it exactly;
* every `>>>` session is replayed in a fresh interactive console (or the
  previous one, when the notes say "Continuing the session above") whose working
  directory is the temporary folder, and its output compared with the notes
  (for tracebacks only the last line is compared, because the "File ..."
  lines differ by version). A session with no output at all is a "predict the
  output" question: it is run, and its answer is checked in section 3;
* every script whose first line is "# name.py" is run in the temporary folder.
  The `text` block right after it (blank gap or an "Output:"/"Sample runs"
  line) must equal its real output; a script with no output block must print
  nothing. Scripts that call input() are fed STDIN below, and the typed value
  is echoed as a terminal shows it; several sample runs are separated by a
  blank line. Scripts that stop with an error are compared on the output
  before the traceback and on the traceback's last line;
* other Python blocks (fragments) must compile and run without an error;
* every `text` block must be used by one of the rules above;
* the mode table, byte counts and numbers stated in prose and answers are
  recomputed in section 3, for Linux/macOS and for Windows.

Two modes. The script first runs everything as on Linux/macOS, comparing
tracebacks of scripts in full (the folder path is shown as "..." in the notes;
on Python 3.13+ the ^ marks may be drawn as ~~~^^^, see same_trace())
and REPL tracebacks on their last line. It then runs itself again with
SIM_WINDOWS=1, which simulates Windows text files: every text-mode open() is
the pure-Python io implementation (_pyio.open) with os.linesep = "\r\n", so
"\n" is stored as "\r\n" on write and turned back into "\n" on read, exactly as
on Windows. In that mode input files are written with "\r\n" (as Notepad
does), result files must hold "\r\n" line endings, and every printed output
must still match the notes, so no platform-dependent number can hide in an
output block. (_pyio words a few error messages differently, so in Windows
mode tracebacks are compared on the exception name only; the normal run
checks the exact messages.)
"""
import _pyio
import builtins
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

HERE = Path(__file__).parent
md = (HERE / "unit-07.md").read_text(encoding="utf-8")
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m.group(1), textwrap.dedent(m.group(2)), m.start(), m.end()) for m in FENCE.finditer(md)]

WINDOWS = os.environ.get("SIM_WINDOWS") == "1"
NL = "\r\n" if WINDOWS else "\n"
TMP = Path(tempfile.mkdtemp())
os.chdir(TMP)
PY = sys.executable
checked = {"repl": 0, "script": 0, "error": 0, "input_file": 0, "result_file": 0, "fragment": 0, "predict": 0}

# Values typed by the user in each sample run (one string per run).
STDIN = {
    "expense_add.py": ["momo\n180\n", "bus fare\n25\n", "notebook\n85.5\n", "momo\n150\n"],
}
used_stdin = set()

# Binary input used by copy_photo.py: "a picture of 2,048 bytes".
(TMP / "logo.png").write_bytes(bytes(range(256)) * 8)

WIN_PATCH = (
    "import builtins, os, _pyio\n"
    "os.linesep = '\\r\\n'\n"
    "builtins.open = _pyio.open\n"
)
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
RUN_ONLY = "import runpy, sys\nrunpy.run_path(sys.argv[1], run_name='__main__')\n"
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")


def norm(s):
    """Ignore trailing spaces on each line and trailing blank lines."""
    return "\n".join(line.rstrip() for line in s.rstrip("\n").splitlines())


def last_line(s):
    lines = [l for l in s.rstrip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def script_name(src):
    m = re.match(r"#\s*(\w+\.py)\b", src)
    return m.group(1) if m else None


def gap_before(k):
    prev_end = blocks[k - 1][3] if k else 0
    lines = [l for l in md[prev_end:blocks[k][2]].splitlines() if l.strip()]
    return lines[-1].strip() if lines else ""


def is_marks(line):
    """A line of only ^ and ~ marks under a line of code in a traceback."""
    return line.strip() != "" and set(line.strip()) <= set("^~")


def same_trace(notes, real):
    """The notes show Python 3.12 tracebacks, where the marks are all '^'.
    Python 3.13 and newer draw the same marks with '~' and '^' (such as
    '~~~^^^^^^'). Both forms are accepted explicitly: every other line must be
    identical, and a marks line must start in the same column and have the same
    length; on 3.12 it must be identical too."""
    a, b = notes.splitlines(), real.splitlines()
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if is_marks(x) and is_marks(y) and sys.version_info >= (3, 13):
            if len(x) != len(y) or len(x) - len(x.lstrip()) != len(y) - len(y.lstrip()):
                return False
        elif x != y:
            return False
    return True


@contextlib.contextmanager
def windows_files():
    """Inside this block, text files behave as on Windows (only in SIM_WINDOWS mode)."""
    if not WINDOWS:
        yield
        return
    saved = builtins.open, os.linesep
    builtins.open, os.linesep = _pyio.open, "\r\n"
    try:
        yield
    finally:
        builtins.open, os.linesep = saved


def run_script(src, name, stdin_text=None):
    f = TMP / name
    f.write_text(src, encoding="utf-8")
    if WINDOWS:
        wrapper = WIN_PATCH + (WRAPPER if stdin_text is not None else RUN_ONLY)
        r = subprocess.run([PY, "-c", wrapper, str(f)], input=stdin_text or "", capture_output=True,
                           text=True, cwd=TMP, timeout=20, env=ENV)
    elif stdin_text is None:
        r = subprocess.run([PY, str(f)], capture_output=True, text=True, cwd=TMP, timeout=20, env=ENV)
    else:
        r = subprocess.run([PY, "-c", WRAPPER, str(f)], input=stdin_text, capture_output=True,
                           text=True, cwd=TMP, timeout=20, env=ENV)
    return r.stdout, r.stderr, r.returncode


def replay(session, console=None):
    console = console or code.InteractiveConsole({"__name__": "__main__"})
    pairs = []
    lines = session.rstrip("\n").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not (line.startswith(">>>") or line.startswith("...")):
            raise AssertionError(f"unexpected line in session: {line!r}")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out), windows_files():
            console.push(line[4:])
        i += 1
        exp = []
        while i < len(lines) and not (lines[i].startswith(">>>") or lines[i].startswith("...")):
            exp.append(lines[i])
            i += 1
        pairs.append(("\n".join(exp), out.getvalue().replace("_pyio.", "_io.")))
    return pairs, console


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    if exp.startswith("Traceback"):
        if WINDOWS:
            return last_line(exp).split(":")[0] == last_line(act).split(":")[0]
        return last_line(exp) == last_line(act)
    return norm(exp) == norm(act)


INPUT_RE = re.compile(r"The file `([^`]+)` contains:$")
RESULT_RE = re.compile(r"Now `([^`]+)` contains:$")
OUTPUT_GAP = re.compile(r"\s*((Output|Sample runs?)[^\n]*:\s*)?")
ERROR_LINE = re.compile(r"^([\w.]+Error|io\.UnsupportedOperation)\b")

# ---------- 1. Walk the blocks in document order -----------------------------
used = set()
last_console = None
for k, (lang, body, start, end) in enumerate(blocks):
    if k in used or lang == "mermaid":
        continue
    gap = gap_before(k)

    if lang == "text":
        m = RESULT_RE.search(gap)
        if m:
            real = (TMP / m.group(1)).read_bytes().decode("utf-8")
            assert real == body.replace("\n", NL), f"{m.group(1)} differs:\n--- notes ---\n{body}\n--- real ---\n{real}"
            checked["result_file"] += 1
            continue
        m = INPUT_RE.search(gap)
        if m:
            (TMP / m.group(1)).write_bytes(body.replace("\n", NL).encode("utf-8"))
            checked["input_file"] += 1
            continue
        raise AssertionError(f"text block not checked by any rule:\n{body}")

    assert lang == "python", f"unexpected block language {lang!r}"

    if ">>> " in body:
        # "Continuing the session above" reuses the previous console's variables
        pairs, last_console = replay(body, last_console if "Continuing the session" in gap else None)
        if all(exp == "" for exp, _ in pairs):        # a "predict the output" question
            checked["predict"] += 1
            continue
        for exp, act in pairs:
            assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
        checked["repl"] += 1
        continue

    name = script_name(body)
    if name is None:
        # a fragment: it must compile, and it must run without an error in the
        # folder as it is at this point (amount: a value for the Q15 fragments)
        code_obj = compile(body, "fragment.py", "exec")
        with contextlib.redirect_stdout(io.StringIO()), windows_files():
            ns = {"amount": 50}
            exec(code_obj, ns)
            if hasattr(ns.get("f"), "close"):
                ns["f"].close()
        checked["fragment"] += 1
        continue

    expected = None
    if k + 1 < len(blocks):
        nlang, nbody, nstart, _ = blocks[k + 1]
        if nlang == "text" and OUTPUT_GAP.fullmatch(md[end:nstart]):
            expected = nbody
            used.add(k + 1)

    if "input(" in body:
        real = []
        for s in STDIN[name]:
            out, err, rc = run_script(body, name, s)
            assert rc == 0, f"{name}: {err}"
            real.append(norm(out))
        used_stdin.add(name)
        actual = "\n\n".join(real)
        assert norm(expected) == actual, f"{name} mismatch:\n--- notes ---\n{expected}\n--- real ---\n{actual}"
        checked["script"] += 1
        continue

    out, err, rc = run_script(body, name)
    if expected is not None and ERROR_LINE.match(last_line(expected)):
        assert rc != 0, f"{name}: expected an error"
        before, _, trace = expected.partition("Traceback")
        assert norm(out) == norm(before), f"{name}: output before the error differs"
        if WINDOWS:
            assert last_line(err).split(":")[0] == last_line(expected).split(":")[0], err
        else:   # the whole traceback, with the folder path shown as "..."
            real_trace = err.replace(str(TMP), "...")
            assert same_trace(norm("Traceback" + trace), norm(real_trace)), f"{name} traceback:\n{real_trace}"
        checked["error"] += 1
        continue
    assert rc == 0, f"{name}: {err}"
    assert norm(out) == norm(expected or ""), f"{name} mismatch:\n--- notes ---\n{expected}\n--- real ---\n{out}"
    checked["script"] += 1

assert not set(STDIN) - used_stdin, f"unused STDIN entries: {set(STDIN) - used_stdin}"
assert (TMP / "logo_copy.png").read_bytes() == (TMP / "logo.png").read_bytes()


# ---------- 2. The mode table in 7.1 ----------------------------------------
def need(text):
    assert text in md, f"not found in notes: {text!r}"


def probe(mode, exists):
    """Return (outcome, can_read, can_write, pointer, kept_old) for a mode."""
    p = TMP / "probe.txt"
    if p.exists():
        p.unlink()
    if exists:
        p.write_text("OLD\n", encoding="utf-8")
    try:
        f = open(p, mode, encoding="utf-8")
    except FileNotFoundError:
        return ("FileNotFoundError",)
    except FileExistsError:
        return ("FileExistsError",)
    with f:
        pos = f.tell()
        can_read, can_write = f.readable(), f.writable()
        if can_write:
            f.seek(0)
            f.write("N")
    after = p.read_text(encoding="utf-8")
    outcome = ("created" if not exists else "truncated" if after in ("N", "") else "kept")
    if exists and after == "OLD\nN":
        where = "end"
    elif can_write:
        where = "start"
    else:
        where = None
    return (outcome, can_read, can_write, "start" if pos == 0 else "end", where)


table = {  # mode: (exists outcome, missing outcome, read, write, pointer start)
    "r": ("kept", "FileNotFoundError", True, False, "start"),
    "w": ("truncated", "created", False, True, "start"),
    "a": ("kept", "created", False, True, "end"),
    "x": ("FileExistsError", "created", False, True, "start"),
    "r+": ("kept", "FileNotFoundError", True, True, "start"),
    "w+": ("truncated", "created", True, True, "start"),
    "a+": ("kept", "created", True, True, "end"),
}
yes = {True: "yes", False: "no"}
for mode, (ex, miss, rd, wr, ptr) in table.items():
    e, m = probe(mode, True), probe(mode, False)
    assert e[0] == ex, (mode, e)
    assert m[0] == miss, (mode, m)
    info = e if len(e) > 1 else m
    assert info[1:4] == (rd, wr, ptr), (mode, info)
    if mode in ("a", "a+"):
        assert e[4] == "end"               # writes go to the end even after seek(0)
    row = f"| `{mode}` |"
    line = next(l for l in md.splitlines() if l.startswith(row) and "|" in l[len(row):] and ("yes" in l or "no" in l))
    cells = [c.strip() for c in line.strip("|").split("|")]
    assert cells[2] == yes[rd] and cells[3] == yes[wr], line
    words = {"kept": ("opens it", "keeps contents"), "truncated": ("**truncates** it",),
             "created": ("creates it",), "FileNotFoundError": ("`FileNotFoundError`",),
             "FileExistsError": ("`FileExistsError`",)}
    assert cells[4] in words[ex], line
    assert cells[5] in words[miss], line
    assert cells[6].startswith(ptr), line
checked["mode_table"] = len(table)

# ---------- 3. Numbers and claims in prose, checks and answers ---------------
def sim_open(windows):
    """open() as on Linux/macOS (windows=False) or as on Windows (True)."""
    def opener(*a, **k):
        saved = os.linesep
        os.linesep = "\r\n" if windows else "\n"
        try:
            return _pyio.open(*a, **k)
        finally:
            os.linesep = saved
    return opener


def make(name, text, windows):
    """Write a text file as a student's editor would on that system."""
    (TMP / name).write_bytes(text.replace("\n", "\r\n" if windows else "\n").encode("utf-8"))


# 7.1 write() return values (characters: the same on every system); buffer demo
assert len("Lab closed on Saturday.\n") == 24 and len("Bring your ID card.\n") == 20
need("has 23 characters, plus 1 for `\\n`, so 24")
assert len("Momo Rs 180") == 11 and len("Practical exam on Monday.\n") == 26
# 7.2 bytes in marks.txt: 15 on Linux/macOS, 20 on Windows; 1000000 takes 8 (9)
for win, size in ((False, 15), (True, 20)):
    with sim_open(win)("m.txt", "w", encoding="utf-8") as f:
        for n in [78, 92, 65, 88, 45]:
            f.write(f"{n}\n")
    assert os.path.getsize("m.txt") == size
assert os.path.getsize("marks.txt") == (20 if WINDOWS else 15)
need("5 × 3 = 15 bytes")
need("5 × 4 = 20 bytes")
assert len("1000000\n") == 8 and len("1000000\r\n") == 9
need("1000000 takes 8 bytes (9 on Windows)")
need("3 bytes on Linux/macOS, 4 on Windows")
# 7.2 check 3
assert "-".join(["2026", "11", "27"]) == "2026-11-27"
try:
    "-".join([2026, 11, 27])
    raise AssertionError
except TypeError as e:
    need(f"`TypeError: {e}`")
# 7.3 example and fixes
assert 78 + 92 + 65 + 88 + 45 == 368 and 368 / 5 == 73.6
need("78 + 92 + 65 + 88 + 45 = 368, and 368 / 5 = 73.6")
assert (78 + 92 + 65 + 88) / 4 == 80.75 and (112 + 98 + 130 + 125) / 4 == 116.25
assert int("78\n") == 78 and int(" 45\n") == 45
assert 78 + 92 == 170 and 85 + 74 == 159
# 7.3 check 3: read(3) then readline on "Kathmandu\n"
for win in (False, True):
    make("k.txt", "Kathmandu\n", win)
    with sim_open(win)("k.txt", encoding="utf-8") as f:
        f.read(3)
        assert f.readline() == "hmandu\n"
need("`'hmandu\\n'`")
# 7.3 Your turn
assert round(180 + 120.50 + 45.25 + 60, 2) == 405.75
need("180 + 120.50 + 45.25 + 60 = 405.75")
# 7.3 check 1: int("\n") message
try:
    int("\n")
    raise AssertionError
except ValueError as e:
    need(f"ValueError: {e}")
# 7.4 expense totals
assert 180 + 150 == 330 and 330 + 25 + 85.50 == 440.50
need("Momo: 180 + 150 = 330. Total: 330 + 25 + 85.50 = 440.50")
# 7.4 check 3: a space separator breaks "bus fare"
assert len("bus fare 25.00".split()) == 3 and len("bus fare,25.00".split(",")) == 2
# 7.4 Your turn: a second run gives 6 names
src = next(b for l, b, _, _ in blocks if b.startswith("# attendance.py"))
out, err, rc = run_script(src, "attendance.py")
assert rc == 0 and out == "6 names in the file\n", out + err
need("it prints `6 names in the file`")
# 7.5 w+ session: tell() after writing would be 29 (31 on Windows)
for win, pos in ((False, 29), (True, 31)):
    with sim_open(win)("t.txt", "w+", encoding="utf-8") as f:
        assert f.write("Pay college fee\nBuy notebook\n") == 29
        assert f.tell() == pos
need("would give 29 on Linux/macOS and 31 on Windows")
# 7.5 positions.py: pos is 5 (6 on Windows)
for win, pos in ((False, 5), (True, 6)):
    make("mm.txt", "Momo\nChowmein\nThukpa\n", win)
    with sim_open(win)("mm.txt", encoding="utf-8") as f:
        f.readline()
        assert f.tell() == pos
need("take 5 bytes on Linux/macOS and 6 on Windows, so `pos` is 5 or 6")
# 7.5 binary demo
assert len(b"ROLL-2026-042") == 13 and 13 - 3 == 10
need("to position 13 − 3 = 10")
# 7.5 characters versus bytes (one line: the same on every system)
s = "Namaste नमस्ते"
assert len(s) == 14 and len(s.encode("utf-8")) == 26 and len("नमस्ते") == 6
assert len("नमस्ते".encode("utf-8")) == 18 and len("न".encode("utf-8")) == 3
need("14 characters but 8 + 18 = 26 bytes")
# 7.5 counter.py: without seek(0) the file would hold 99 then 100
p = TMP / "v.txt"
p.write_text("99\n", encoding="utf-8")
with open(p, "r+", encoding="utf-8") as f:
    c = int(f.read()) + 1
    f.write(str(c) + "\n")
assert p.read_text(encoding="utf-8") == "99\n100\n"
# 7.5 counter.py is correct on Windows even when the count goes down (truncate)
for win in (False, True):
    make("v.txt", "100\n", win)
    with sim_open(win)("v.txt", "r+", encoding="utf-8") as f:
        c = int(f.read()) - 1
        f.seek(0)
        f.write(str(c) + "\n")
        f.truncate()
    assert (TMP / "v.txt").read_bytes() == ("99\r\n" if win else "99\n").encode()
# 7.5 misconception: writing "7" over "100" gives 700 on both systems
for win in (False, True):
    make("v.txt", "100\n", win)
    with sim_open(win)("v.txt", "r+", encoding="utf-8") as f:
        f.write("7")
        f.seek(0)
        assert f.read() == "700\n"
# 7.5 check 3: Rs 900 over Rs 1500 with r+
p.write_text("Rs 1500", encoding="utf-8")
with open(p, "r+", encoding="utf-8") as f:
    f.write("Rs 900")
assert p.read_text(encoding="utf-8") == "Rs 9000"
need("so the file holds `Rs 9000`")
# 7.5 check 2: nonzero end-relative seek in text mode
with open("menu.txt", encoding="utf-8") as f:
    try:
        f.seek(-10, 2)
        raise AssertionError
    except io.UnsupportedOperation as e:
        need(f"`io.UnsupportedOperation: {e}`")
# 7.5 Your turn (city.txt): pos 10 or 11, end 18 or 20; seek(10) on Windows reads '\n'
for win, pos, size in ((False, 10, 18), (True, 11, 20)):
    make("c.txt", "Kathmandu\nPokhara\n", win)
    with sim_open(win)("c.txt", encoding="utf-8") as f:
        assert f.read(4) == "Kath" and f.tell() == 4
        f.readline()
        assert f.tell() == pos
        assert f.seek(0, 2) == size
        f.seek(10)
        assert f.readline() == ("\n" if win else "Pokhara\n")
need("10 on Linux/macOS (`Kathmandu` plus a 1-byte line ending) but 11 on Windows")
need("`seek(0, 2)` would return 18 on Linux/macOS and 20 on Windows")
need("and `readline()` returns just `'\\n'`")
# truncate() cuts at the pointer
p.write_text("100\n", encoding="utf-8")
with open(p, "r+", encoding="utf-8") as f:
    f.write("7\n")
    f.truncate()
assert p.read_text(encoding="utf-8") == "7\n"
# Before you start
assert [str(n) for n in [4, 5]] == ["4", "5"]
# Q4: write() returns 13
assert len("Fee: Rs 4500\n") == 13
need("**Q4.** The shell shows `13`")
assert (TMP / "fee.txt").exists()
# Q9: 1..10
assert sum(range(1, 11)) == 55 and 55 / 10 == 5.5
# Q14: average and topper
assert (78 + 92 + 35 + 64) / 4 == 67.25 and 78 + 92 + 35 + 64 == 269
need("(78 + 92 + 35 + 64) / 4 = 269 / 4 = 67.25")
# No [verify] marker is left on the encoding claims
assert "PEP 686" not in md and "[verify]" not in md.split("## Further reading")[0]

mode = "simulated Windows (\\r\\n)" if WINDOWS else "Linux/macOS (\\n)"
print(f"unit-07.verify.py [{mode}]: all checks passed {checked}")

# Run the whole check again with simulated Windows text files.
if not WINDOWS:
    r = subprocess.run([PY, str(Path(__file__).resolve())], env=dict(os.environ, SIM_WINDOWS="1"),
                       capture_output=True, text=True, cwd=HERE, timeout=300)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        sys.exit("simulated Windows run failed")
