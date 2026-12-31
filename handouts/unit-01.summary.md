# Unit 1: Introduction to Python — Summary

## Big ideas

- Python is a free, high-level, general-purpose, interpreted language with simple, readable syntax.
- Guido van Rossum started Python at CWI in 1989. Python 3.0 (2008) was not backward compatible; Python 2 reached end of life on 1 January 2020, so always use Python 3.
- Install from python.org, make sure Python is on PATH, and check with `python --version`, `python3 --version` or `py --version`.
- Interactive mode (`>>>`) shows values automatically; script mode runs a saved `.py` file and needs `print()`. Either way, Python compiles to bytecode and the PVM runs it.
- `help()` and pydoc show docstrings, `dir()` lists names, docs.python.org gives the full detail. Unlike C, C++ and Java, Python is dynamically typed and uses indentation, but is slower for heavy calculations.

## Key terms

| Term | Meaning |
|--------------------------|----------------------------------------------------------------|
| Translator | a program that turns source code into a form the computer can run |
| Compiler / interpreter | translates the whole program before it runs / translates and runs it step by step |
| Machine code | binary instructions that the CPU runs directly |
| PATH | the list of folders the operating system searches for commands |
| Expression / statement | code that produces a value (`24 * 7`) / one complete instruction (`print("Hi")`) |
| Interactive mode (REPL) | one statement at a time at `>>>`; Read–Evaluate–Print Loop |
| Script mode | save a program in a `.py` file and run the whole file |
| Bytecode / PVM | low-level instructions made from source code / the part of the interpreter that runs them |
| Docstring | triple-quoted text at the start of a function, module or class; shown by `help()` |
| Static / dynamic typing | types declared and checked before running / types belong to values, checked while running |

## Algorithms and code at a glance

- **Reading a version number:** split *major.minor.micro*; compare major, then minor, as whole numbers (3.12 is newer than 3.9).
- **Fixing a failed check on Windows:** (1) Store opens, so Python is not on PATH. (2) Test `py --version`. (3) Use `py`, or rerun the installer, Modify, add to PATH. (4) Check again in a **new** Command Prompt.
- **Commands:** Windows `py` (always) or `python` (if on PATH); macOS and Linux `python3`.
- **Running a script:** `python hello.py` (`python3` on macOS/Linux, or `py`), or IDLE: File → New File, save, Run → Run Module (F5).
- **Help:** `help(len)`; `import math` then `dir(math)`; `python3 -m pydoc math.sqrt`; docs.python.org. **Execution:** source → compiler (SyntaxError here) → bytecode → PVM → output.

## Comparing languages

C++ is like C, but its memory can also be managed with smart pointers.

| Criterion | C | Java | Python |
|-------------|--------------------------|--------------------------|--------------------------------|
| Translation | machine code | bytecode, run by the JVM | bytecode (automatic), run by the PVM |
| Typing | static | static | dynamic |
| Code blocks | braces `{ }` | braces `{ }` | indentation |
| Memory | manual (`malloc`/`free`) | garbage collector | automatic |

## Mistakes to avoid

- "Python 3.9 is newer than 3.12." No: the parts are whole numbers; 12 > 9.
- "I installed Python, so `python` always works." No: it may not be on PATH, or the name is `python3` or `py`. Check with `--version`.
- "My script shows nothing, so Python is broken." No: script mode does not echo values; use `print()`.
- "Python has no compiler." No: it compiles to bytecode; the PVM interprets it.

## Exam checklist

- I can define Python, name its creator and two features; tell interactive from script mode; explain `help()`, `dir()` and the PATH box. *(2 marks)*
- I can explain why `print "Good morning"` or a script with only `12 * 4500` fails, and fix it. *(2 marks)*
- I can describe Python's history, draw how a program is executed, compare Python with C under five headings, and write the Windows install steps. *(5 marks)*
- I can discuss Python's features and limits, run code four ways with a script and its output, and diagnose lab problems (Q14). *(10 marks)*
