# Unit 1: Introduction to Python

## Session 1: What Python is, and its history (1.1, 1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{program}} is a set of instructions that tells a computer how to do a task. Python is a {{high-level}}, general-purpose, {{interpreted}} programming language.

**2.** The CPU runs only {{machine code}} (0s and 1s). A {{translator}} changes source code into a form the computer can run. A {{compiler}} translates the whole program before it runs; an {{interpreter}} translates and runs it step by step.

**3.** At the `>>>` prompt, `24 * 7` shows {{168}}. `print` is a {{function}}: a named piece of code that does one job.

**4.** Main features of Python: simple, readable syntax; interpreted; interactive; dynamically typed; free and open source; portable; large standard library; automatic memory management. In `bill.py`, we never said "plates is a whole number": this is {{dynamic typing}}.

**5.** Python was created by {{Guido van Rossum}} at CWI, Amsterdam, starting in {{1989}}. It is named after {{Monty Python's Flying Circus}}, not the snake.

| Year | Event |
|------|-------------------------|
| 1991 | First public release, 0.9.0 |
| 2008 | {{Python 3.0}} |
| {{2020}} | Python 2 end of life (1 January) |

**6.** In Python 3, `print "Hi"` gives a {{SyntaxError}}; write {{print("Hi")}}. `7 / 2` gives {{3.5}}. Version `3.12.3`: major {{3}}, minor {{12}}, bug-fix 3. Which is newer, 3.9.6 or 3.12.3? {{3.12.3}}

**7.** Why may a Python 2 program fail when you run it with Python 3?

::: answer 3
Python 3 is not backward compatible: it changed some rules. For example, `print` is a function in Python 3, so `print "Hi"` (Python 2 style) is a SyntaxError; it must be `print("Hi")`.
:::

## Session 2: Installing Python and checking it (1.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{PATH}} is a list of folders that the operating system searches when you type a command name. A {{terminal}} is a window where you type commands as text.

**2.** Download Python only from {{python.org}}, because other sites may give old versions or harmful software.

**3.** Windows Route B: tick {{"Add python.exe to PATH"}}, then click Install Now. Route A: type {{py}} in Command Prompt; it installs Python.

**4.** Complete the table.

| System | Command to check Python |
|------------|--------------------------------------------------------|
| Windows | {{`py --version`}} (always), or {{`python --version`}} (if on PATH) |
| macOS | {{`python3 --version`}} |
| Linux | {{`python3 --version`}} |

**5.** Sita types `python --version` and the Microsoft Store opens. She tries `py --version` and sees a version, so Python is installed; only {{PATH}} is missing. After a PATH fix she must open a {{new}} Command Prompt, because a terminal reads PATH only when it starts.

**6.** The command I typed in the lab, and its output:

`C:\> ` \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ → \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**7.** "I installed Python, so typing `python` will always work." What is wrong with this?

::: answer 3
Installation can succeed while the terminal still cannot find Python: its folder may not be in PATH, or the system uses the name `python3` or `py`. Always check with `--version`.
:::

## Session 3: Running Python (1.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Interactive}} mode: type one statement at a time at the `>>>` prompt and see each result at once. It is also called the REPL: Read, {{Evaluate}}, Print, {{Loop}}. {{Script}} mode: save the program in a `.py` file and run the whole file.

**2.** A line starting with {{#}} is a comment: Python ignores it.

**3.** Complete `mess_fee.py` (food Rs 4,500 per month) and its output. In IDLE, run it with *Run → Run Module* ({{F5}}).

```python
print("1 month:", 4500 * 1)
print("6 months:", 4500 * 6)
{{print("12 months:", 4500 * 12)}}
```

Output: `1 month: 4500`, `6 months:` {{27000}}, `12 months:` {{54000}}

**4.** Lab doctor: `python hello.py` typed at `>>>` gives a SyntaxError. Cause: it is a {{terminal}} command, not Python code. Fix: type {{exit()}} first.

**5.** When you run a file: (1) the {{compiler}} checks the grammar and makes {{bytecode}}; a SyntaxError stops here and {{no line}} runs. (2) The {{PVM}} (Python Virtual Machine) runs the bytecode one instruction at a time.

| Criterion | Interactive mode | Script mode |
|---------------------|-----------------------|-----------------------|
| Shows expression values | {{automatically}} | {{only with print()}} |
| Code saved? | {{no}} | {{yes, in the file}} |

**6.** A script contains only `150 + 250`. Why does it show nothing?

::: answer 3
Interactive mode shows the value of an expression automatically; script mode does not. The script calculates 400 but never shows it. Write `print(150 + 250)`.
:::

## Session 4: Documentation and comparing languages (1.5, 1.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `round(6.5)` gives {{6}} and `round(7.5)` gives {{8}}: a value exactly halfway is rounded toward the {{even}} one. `help(round)` gave the summary; {{docs.python.org}} gave the detail.

**2.** {{help()}} shows the docstring of a function or module. {{dir()}} returns a list of the names inside it. From the terminal, `python3 -m` {{pydoc}} `math.sqrt` shows the same documentation.

**3.** A comment starts with {{#}} and Python ignores it. A {{docstring}} is triple-quoted text at the start of a function, module or class; Python keeps it and `help()` shows it.

**4.** Hello, World! in Python is one line: {{print("Hello, World!")}}. C and Java need a {{main}} function, braces and semicolons.

**5.** Complete the comparison.

| Criterion | C | Java | Python |
|-------------|---------------|----------------|-----------------|
| Translation | {{machine code}} | bytecode, run by the {{JVM}} | bytecode, run by the {{PVM}} |
| Typing | static | {{static}} | {{dynamic}} |
| Code blocks | braces `{ }` | braces `{ }` | {{indentation}} |
| Memory | manual | automatic | {{automatic}} |

**6.** Forgetting to indent the line under an `if` in Python gives an {{IndentationError}}.

**7.** A program must run as fast as possible on a small device with little memory. Python or C? Justify.

::: answer 3
C. It compiles to fast machine code and gives close control of memory. Python needs an interpreter, uses more memory and runs heavy work more slowly.
:::
