"""Verify every code example and printed output in Unit 2 notes.

Code is extracted from unit-02.md itself, so the notes and this script cannot
drift apart (same approach as unit-01.verify.py):

* every block containing a `>>>` session is replayed in a fresh interactive
  console and its output compared with the notes (for error messages only the
  last line is compared, because the "File ..." lines differ by version);
* every stand-alone Python script block is run and compared with the `text`
  output block(s) that follow it. For scripts that call input(), the text
  block is a sample run: the typed values are read from it (the text after
  each prompt), fed to the program through stdin, and echoed back, so the
  result looks exactly like the terminal. Several sample runs may follow one
  script;
* if a sample run ends in a traceback, the output before it is compared
  exactly, and the error line and line number are compared;
* token counts in the tokens topic are checked with the tokenize module;
* every Python block must be checked by one of the rules above or by an
  explicit check in section 5, or the script fails.
"""
import code
import contextlib
import io
import keyword
import re
import subprocess
import sys
import tempfile
import textwrap
import tokenize
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-02.md").read_text()
blocks = re.findall(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M)
blocks = [(lang, textwrap.dedent(body)) for lang, body in blocks]

TMP = Path(tempfile.mkdtemp())
PY = sys.executable
checked = {"repl": 0, "script": 0, "sample_run": 0}
done = set()  # indexes of blocks that have been checked

RUNNER = TMP / "_runner.py"
RUNNER.write_text(textwrap.dedent('''
    import builtins, runpy, sys
    _input = builtins.input
    def echo_input(prompt=""):
        s = _input(prompt)
        sys.stdout.write(s + "\\n")   # show what the user typed, as a terminal does
        return s
    builtins.input = echo_input
    runpy.run_path(sys.argv[1], run_name="__main__")
'''))


def run_script(src, name="snippet.py", stdin=""):
    f = TMP / name
    f.write_text(src)
    r = subprocess.run([PY, str(RUNNER), str(f)], input=stdin, capture_output=True,
                       text=True, cwd=TMP)
    return r.stdout, r.stderr, r.returncode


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
    return pairs


# Error lines that are worded differently on newer Pythons. The notes keep the
# real 3.12 line; from the version given, this exact newer line is accepted too.
NEWER = [
    ((3, 14), "ValueError: too many values to unpack (expected 2)",
     "ValueError: too many values to unpack (expected 2, got 3)"),
]


def same_error_line(notes_line, real_line):
    return notes_line == real_line or any(
        sys.version_info >= v and notes_line == old and real_line == new for v, old, new in NEWER)


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    first = exp.splitlines()[0] if exp else ""
    if first.startswith("Traceback") or first.startswith("  File"):
        return same_error_line(exp.splitlines()[-1], act.splitlines()[-1])
    return exp == act


for k, (lang, body) in enumerate(blocks):
    if ">>> " not in body:
        continue
    for exp, act in replay(body):
        assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
    checked["repl"] += 1
    done.add(k)


# ---------- 2. Scripts and their output / sample runs -----------------------
def typed_values(script, transcript):
    """Read what the user typed from a sample run: the text after each prompt."""
    prompts = re.findall(r'input\("([^"]*)"\)', script)
    assert all(prompts), "every input() in the notes should have a prompt"
    typed = []
    for line in transcript.splitlines():
        if line.startswith("Traceback"):
            break
        hits = [p for p in prompts if line.startswith(p)]
        if hits:
            typed.append(line[len(max(hits, key=len)):])
    return typed, prompts


def compare_run(script, transcript, name):
    uses_input = "input(" in script
    stdin = ""
    if uses_input:
        typed, _ = typed_values(script, transcript)
        stdin = "".join(t + "\n" for t in typed)
    out, err, rc = run_script(script, name, stdin)
    if "Traceback (most recent call last):" in transcript:
        before, tb = transcript.split("Traceback (most recent call last):")
        assert rc != 0, f"{name}: notes show an error but the script ran fine"
        assert out == before, f"{name}: output before error differs:\n{before!r}\n{out!r}"
        assert err.rstrip().splitlines()[-1] == tb.rstrip().splitlines()[-1], err
        exp_line = re.findall(r"line (\d+), in <module>", tb)
        real_line = re.findall(re.escape(name) + r'", line (\d+)', err)
        assert exp_line[-1:] == real_line[-1:], (exp_line, real_line)
    else:
        assert rc == 0, f"{name} failed:\n{err}"
        assert out == transcript, f"{name} output mismatch:\n--- notes ---\n{transcript}\n--- real ---\n{out}"


for k, (lang, body) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    m = re.match(r"# (\w+\.py)", body)
    name = m.group(1) if m else f"block{k}.py"
    if k + 1 >= len(blocks):
        continue
    nxt_lang, nxt = blocks[k + 1]
    if nxt_lang != "text" or nxt.startswith("$ "):
        continue  # handled by section 3 or 5
    compare_run(body, nxt, name)
    done.update({k, k + 1})
    checked["script"] += 1
    # further sample runs of the same input() program
    j = k + 2
    _, prompts = typed_values(body, "") if "input(" in body else (None, [])
    while prompts and j < len(blocks) and blocks[j][0] == "text" and \
            any(blocks[j][1].startswith(p) for p in prompts):
        compare_run(body, blocks[j][1], name)
        done.add(j)
        checked["sample_run"] += 1
        j += 1
    if "input(" in body:
        checked["sample_run"] += 1

# ---------- 4. Helpers for explicit checks -----------------------------------
def output_of(src):
    out, err, rc = run_script(src)
    assert rc == 0, err
    return out


def error_of(src):
    try:
        exec(compile(src, "<check>", "exec"), {})
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"
    raise AssertionError(f"expected an error from {src!r}")


def n_tokens(src):
    skip = {tokenize.ENCODING, tokenize.NEWLINE, tokenize.NL, tokenize.ENDMARKER, tokenize.COMMENT}
    return len([t for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type not in skip])


def valid_identifier(name):
    return name.isidentifier() and not keyword.iskeyword(name)


def block_index(lang, startswith):
    hits = [k for k, (l, b) in enumerate(blocks) if l == lang and b.startswith(startswith)]
    assert len(hits) == 1, (startswith, hits)
    return hits[0]


# ---------- 5. Explicit checks: tables, prose claims, answers ----------------
# 2.1 character set
assert ord("C") == 67 and ord("B") == 66 and ord("T") == 84 and ord("t") == 116
assert "**UTF-8**" in md and "Python 3.12" in md

# 2.3 keyword table must equal keyword.kwlist; soft keywords
kw_section = md[md.index("### Keywords"):md.index("### Identifiers")]
table_kw = re.findall(r"`([^`]+)`", "\n".join(l for l in kw_section.splitlines() if l.startswith("| `")))
assert table_kw == keyword.kwlist, table_kw
assert len(keyword.kwlist) == 35 and "35 keywords" in md
assert {"_", "case", "match", "type"} <= set(keyword.softkwlist)
assert "`match`, `case`, `type`, `_`" in md
import builtins
assert "print" not in keyword.kwlist and hasattr(builtins, "print")
# 2.3 check Q1 and practice Q3: valid identifiers
assert [valid_identifier(x) for x in ["_total", "2go", "roll_no", "for", "first name", "Price1"]] == \
    [True, False, True, False, False, True]
assert [valid_identifier(x) for x in ["_count", "2nd_sem", "total-marks", "Roll_No", "if"]] == \
    [True, False, False, True, False]
# 2.3 example, check Q2 and try: token counts
assert n_tokens("discount = price * 0.1\n") == 5
assert n_tokens("area = 12.5 * width\n") == 5
assert n_tokens('print("Momo", plates * 180)\n') == 8 and "Total: 8 tokens" in md
# 2.3: print is not a keyword; reusing it breaks print()
assert error_of('print = 5\nprint("Hi")\n') == "TypeError: 'int' object is not callable"
# 2.3 literal claims
assert 0b1010 == 10 and 0o17 == 15 and 0xFF == 255 and 1_000_000 == 1000000 and .5 == 0.5

# 2.2 check Q1 and try
assert [type(v).__name__ for v in (-40, 40.0, "40", False, None, 2 + 0j)] == \
    ["int", "float", "str", "bool", "NoneType", "complex"]
assert [type(v).__name__ for v in ("Buff momo", 2, 150.0, True, None)] == \
    ["str", "int", "float", "bool", "NoneType"]
assert error_of('"25" + 1') == 'TypeError: can only concatenate str (not "int") to str'
assert 25 + 1 == 26 and repr(0.1 + 0.2) == "0.30000000000000004" and 1.5e3 == 1500.0

# 2.4 check Q1 and the balance example arithmetic
x = 5; y = x; x = 8
assert (x, y) == (8, 5)
assert 2000 - 450 == 1550 and 1550 - 380 == 1170

# 2.5 check answers
assert "ValueError: " + error_of("x, y, z = 4, 5").split(": ", 1)[1] in md
assert error_of("x, y, z = 4, 5") == "ValueError: not enough values to unpack (expected 3, got 2)"
a, b = 5, 9
a = b; b = a
assert (a, b) == (9, 9)
p = q = 100; q = 200
assert p == 100
assert error_of("3 = plates").startswith("SyntaxError")

# 2.6 input(): conversions and check answers
assert "7" * 2 == "77" and int(12.5) == 12 and int(12.9) == 12
assert error_of('int("72.5")') == "ValueError: invalid literal for int() with base 10: '72.5'"
assert "invalid literal for int() with base 10: '72.5'" in md
assert 3 * 180.50 == 541.5 and 12.5 * 10 == 125.0

# 2.7 check Q1 output (text block in the Answers)
k = block_index("text", "AB\n")
assert blocks[k][1] == output_of('print("A", "B", sep="")\nprint("C", end="*")\nprint("D")\n') == "AB\nC*D\n"
done.add(k)
percent = 78.456
assert f"{percent:.2f}%" == "78.46%" and 'f"{percent:.2f}%"' in md
assert error_of('print("Rs " + 540)') == 'TypeError: can only concatenate str (not "int") to str'
assert output_of('print("Kathmandu", "Pokhara", sep=" -> ", end="!\\n")\n') == "Kathmandu -> Pokhara!\n"
assert "**Q7.** `Kathmandu -> Pokhara!`" in md
# 2.7 comparison table: the three ways all print the same line
total = 541.5
assert ("Total: Rs " + format(total, ".2f")) == f"Total: Rs {total:.2f}" == "Total: Rs {:.2f}".format(total) \
    == "Total: Rs 541.50"
assert output_of('total = 541.5\nprint("Total: Rs", format(total, ".2f"))\n') == "Total: Rs 541.50\n"

# 2.8 eval(): check answers and try
assert eval("4 * 25") == 100 and type(eval("4 * 25")) is int
assert eval("100 - 15 * 2") == 70 and eval("7 / 2") == 3.5 and eval("'momo'") == "momo"
assert error_of('eval("total = 500")') == "SyntaxError: invalid syntax (<string>, line 1)"
assert 3 * 180 + 2 * 120 == 780
assert int("25") == 25 and float("25") == 25.0 and eval("25") == 25 and eval("2 + 3") == 5
assert error_of('int("2 + 3")').startswith("ValueError") and error_of('float("2 + 3")').startswith("ValueError")
import ast
assert ast.literal_eval("[1, 2]") == [1, 2]
assert error_of('import ast\nast.literal_eval("print(1)")').startswith("ValueError")

# Practice Q4 (character set groups) and Q12 (eval examples); Q10, Q14, Q15 arithmetic
assert "Python 3 uses Unicode" in md and "क".isidentifier()
assert eval("2 + 3 * 4") == 14 and eval("10 / 4") == 2.5
assert type(eval("25")) is int and type(eval("2.5")) is float
plates = 3
assert eval("plates * 180") == 540
assert md.count("[verify]") == 0 and "adds a fifth soft keyword, `lazy`" in md
assert 78 + 66.5 + 91 == 235.5 and 235.5 / 300 * 100 == 78.5
assert 4 * 25.0 == 100.0 and 4 * 65.50 == 262.0

# Q15: the junior's script. It is a SyntaxError (class is a keyword); with the
# name fixed, the other bugs behave as the model answer says.
k = block_index("python", 'class = input("Item: ")')
buggy = blocks[k][1]
assert error_of(buggy).startswith("SyntaxError")
assert 4 * "65.50" == "65.5065.5065.5065.50" and '"65.5065.5065.5065.50"' in md
fixed_name = buggy.replace("class =", "item =")
out, err, rc = run_script(fixed_name, "q14.py", "notebooks\n4\n65.50\n")
assert rc == 0 and out.endswith("Total: 65.5065.5065.5065.50\n"), (out, err)
assert "`Total: 65.5065.5065.5065.50`" in md
fixed_price = fixed_name.replace('price = input("Price: ")', 'price = float(input("Price: "))')
out, err, rc = run_script(fixed_price, "q14b.py", "notebooks\n4\n65.50\n")
assert err.rstrip().splitlines()[-1] == 'TypeError: can only concatenate str (not "float") to str', err
done.add(k)

# ---------- 6. Nothing left unchecked ---------------------------------------
unchecked = [(k, l, b.splitlines()[0]) for k, (l, b) in enumerate(blocks)
             if l in ("python", "text") and k not in done]
assert not unchecked, f"code blocks not verified: {unchecked}"

# Version notes and terms added in the compatibility pass
# every mention of PEP 8 spells out the name
assert md.count("PEP") == 3 and len(re.findall(r"PEP 8(\*\*)? \(Python Enhancement Proposal 8\)", md)) == 3
assert "is called a **traceback**: it shows where the error happened, and its last line names the error." in md
# the definition is the first prose use of the word, right after the first traceback shown
assert md.index("traceback") == md.index("**traceback**") + 2
assert md.index("Traceback (most recent call last):") < md.index("**traceback**") < md.index("Traceback (most recent call last):", md.index("**traceback**"))

print(f"unit-02.verify.py: all checks passed {checked}")
