# Unit 1: Introduction to Python — Teacher Guide

## At a glance
**Hours:** 4 (four 60-minute sessions). Sessions 1 and 4 can run in a classroom. Sessions 2 and 3 must run in the computer lab, one student per machine if possible.

**Learning objectives**
1. Define Python and list its main features and uses.
2. Describe Python's history and explain why Python 2 programs may fail in Python 3.
3. Install Python on Windows, macOS or Linux and check the installation.
4. Run Python in interactive mode, script mode, IDLE and a code editor, and choose the right mode.
5. Use `help()`, `dir()`, docstrings, `pydoc` and docs.python.org.
6. Compare Python with C, C++ and Java, and judge which suits a project.

**Hardest ideas**
- **PATH, and "installed" vs "can be found".** Students think "the command does not work" means "Python is not installed".
- **Interactive mode vs script mode.** The REPL shows values automatically; a script does not.
- **"Interpreted" but with a compile step.** Python compiles to bytecode first (Figure 1.5), so a SyntaxError stops the whole file before any line runs.

**Before the install session (Session 2): do a dry run in the lab.** The Windows route the notes recommend, Route A, the *Python install manager* (1.3, "Windows"), has **not been tested on a real Windows machine** for these notes. Install it yourself on one lab computer a few days before, logged in as a normal student account, and check:
- Does the student account have permission to install? If not, ask the lab staff to install Python before the session.
- Route A downloads Python the first time you type `py`, so it needs internet. Is the lab internet fast enough for 40 machines at once? If not, keep the Route B installer (64-bit) on a USB drive.
- Which setup questions appear, and does `python --version` work afterwards in a **new** Command Prompt? Note the exact screens so you can show them in class.
- Does `python` still open the Microsoft Store? If yes, find *Settings → Apps → Advanced app settings → App execution aliases* and note which switches fix it.
- Does the lab reset machines on restart (freeze software)? If yes, the install must be done by the lab staff, not in class.

If Route A gives any trouble, choose Route B for the whole lab. The notes accept both (Practice Q11 gives full marks for either). Students on Windows must all use the same route, so that your instructions match their screens.

Language tip: write key words on the board with a plain meaning: *PATH = the list of folders Windows looks in*, *terminal = the window where you type commands*, *script = a saved `.py` file*.

## Session plan

### Session 1 (60 min): What Python is, and its history (1.1, 1.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" (operating system, `.pdf`, browser) | Before you start |
| 5-10 | Hook: the Bhaktapur shop story; show the concept map | The big picture, Figure 1.1 |
| 10-22 | Mini-lecture: program, high-level language, translator, compiler vs interpreter. Run `print("Namaste, Python!")` and `24 * 7` live on the projector | 1.1, Figure 1.2 |
| 22-28 | Worked example "Spotting Python's features in a real program" (`bill.py`): students name the feature behind each line before you show it | 1.1, features table |
| 28-40 | Mini-lecture: Guido, CWI, the name, the timeline; Python 2 vs 3 table and the `print "Hello"` SyntaxError | 1.2, Figure 1.3 |
| 40-48 | ConcepTest 1 (version numbers): vote, pair discussion, re-vote | 1.2 |
| 48-55 | Worked example "Reading a version number", then the 1.2 "Your turn" (3.9.6 vs "3.10 or newer") in pairs | 1.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Installing Python and checking it (1.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.2 "Check yourself" Q1-Q3 | 1.2 |
| 5-15 | Mini-lecture: PATH and terminal (definitions); Figure 1.4; the route you chose after the dry run, shown on the projector | 1.3, Figure 1.4 |
| 15-35 | Hands-on install. Students follow the route step by step; everyone stops at "check the version" and types `python --version` and `py --version` in a new Command Prompt. Pairs: the first one done helps the neighbour | 1.3 "Windows" |
| 35-43 | ConcepTest 2 (Microsoft Store opens) | 1.3 |
| 43-52 | Worked example "Fixing a failed check on Windows" (Sita): fix any broken machines live using its four steps; then the Linux "Your turn" (Arjun) | 1.3 |
| 52-55 | Board: which command on which system (`py` / `python` / `python3`) | 1.3 key idea |
| 55-60 | Exit ticket, Session 2 | |

If installs take longer, cut 52-55 and set the Arjun "Your turn" as homework. Never cut the version check.

### Session 3 (60 min, lab): Running Python (1.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.3 "Check yourself" Q1-Q2 | 1.3 |
| 5-15 | Live demo: interactive mode (`150 + 250`, `"Kathmandu".upper()`, `exit()`); then `hello.py` in script mode from the terminal | 1.4 |
| 15-25 | Students repeat both, then do the worked example "Choosing a mode and running a script in IDLE" (`mess_fee.py`, F5) | 1.4, IDLE |
| 25-32 | ConcepTest 3 (script with `150 + 250`): vote, then each student *tests it* on their machine before the re-vote | 1.4 misconception |
| 32-42 | In-class activity: "Lab doctor" (see below) | 1.3, 1.4 |
| 42-52 | Mini-lecture: bytecode and PVM; ConcepTest 4 | 1.4, Figure 1.5 |
| 52-55 | Interactive vs script table: students cover the right column and recall it | 1.4 table |
| 55-60 | Exit ticket, Session 3 | |

Show VS Code only if it is installed in the lab; IDLE is enough for this course.

### Session 4 (60 min): Documentation and comparing languages (1.5, 1.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.4 "Check yourself" Q1-Q3 | 1.4 |
| 5-17 | The `round()` mystery as a live demo: `round(7.5)`, `round(6.5)`, `help(round)`, then docs.python.org; then `help(len)`, `import math`, `dir(math)` | 1.5, Figure 1.6 |
| 17-20 | Quick pairs: 1.5 "Check yourself" Q2 (comment vs docstring) | 1.5 |
| 20-32 | Mini-lecture: Hello World in C, Java, Python; Figure 1.7; indentation; `type(x)` | 1.6, Figure 1.7 |
| 32-42 | Think-pair-share on the worked example "Choosing a language for three projects": students choose before you reveal; then 1.6 "Check yourself" Q2 (small device) | 1.6 |
| 42-50 | Comparison table and advantages/disadvantages: build it on the board from student answers | 1.6 tables |
| 50-55 | Exam preview: show Q10 and Q14; point to the marking points in "Answers" | Practice questions |
| 55-60 | Exit ticket, Session 4 | |

Keep each lecture segment to 15 minutes or less, and follow it with a vote, a pair task or typing at the machine.

## ConcepTests

**ConcepTest 1.** Which version is the newest?
A. `3.9.6`  B. `3.12.3`  C. `3.8.10`  D. `2.7.18`
**Answer: B.** A: reads the version as a decimal (3.9 > 3.12), the 1.2 misconception. C: looks at the last number, the biggest one. D: thinks "most numbers after the dot" or has heard 2.7 is "the stable one".

**ConcepTest 2.** Rani types `python --version` on Windows and the Microsoft Store opens. What is most likely?
A. Python is not installed; she must install again.  B. Python is installed but not on PATH; she should try `py --version`.  C. Her Python is too old.  D. She should type `python3`, the correct Windows command.
**Answer: B.** A: equates "command fails" with "not installed" (1.3 misconception). C: confuses *which version* with *where it is*. D: carries the macOS/Linux command to Windows. This is Practice Q14(a).

**ConcepTest 3.** A script `sum.py` contains only the line `150 + 250`. What do you see when you run it?
A. `400`  B. nothing  C. an error message  D. `150 + 250`
**Answer: B.** A: expects the REPL's automatic display in a script. C: thinks "no `print()`" is a mistake Python reports. D: thinks Python shows the source code. This is Practice Q7.

**ConcepTest 4.** A script has two lines: `print("start")` and then `print "end"`. What happens when you run it?
A. `start`, then a SyntaxError  B. only a SyntaxError; nothing is printed  C. `start` and `end`  D. `start`; line 2 is skipped
**Answer: B.** (Checked on Python 3.12.) A: believes "interpreted" means each line is checked only when it is reached; the compile step in Figure 1.5 checks the whole file first. C: does not know the Python 2 `print` rule. D: thinks Python ignores lines it cannot understand.

## In-class activity
**"Lab doctor": diagnose the symptom** (10 min, Session 3, pairs)
Show 5 symptom cards on the projector. For each, the pair writes the **cause** and the **fix** in one line each.
1. `python` opens the Microsoft Store.
2. `'python' is not recognized as an internal or external command`, but Python was installed a minute ago in the same window.
3. A student types `python hello.py` at the `>>>` prompt and gets `SyntaxError: invalid syntax`.
4. A student copied `>>> print("hi")` from the notes into a script and gets a SyntaxError.
5. On Ubuntu, `python --version` says `Command 'python' not found`.

**Expected output:** (1) not on PATH; use `py`, or fix PATH (Sita example). (2) the terminal reads PATH only when it starts; close it and open a new one. (3) `python hello.py` is a terminal command, not Python code; type `exit()` first. (4) `>>>` is the prompt, not code; delete it. (5) use `python3` (Arjun "Your turn"). Then call 2-3 pairs to share. This prepares students for Practice Q14.

## Exit ticket
**Session 1**
1. Give two features of Python in one line each.
2. Why does `print "Hi"` fail in Python 3? *(Python 3 `print` is a function; brackets needed)*

**Session 2**
1. In your own words, what is PATH?
2. Write the command that checks Python on your lab computer, and the output you saw.

**Session 3**
1. `10 * 12` shows `120` at `>>>` but nothing in a script. Why? *(script mode does not show values; use `print()`)*
2. Name the two steps when Python runs a file. *(compile to bytecode; PVM runs it)*

**Session 4**
1. Which tool lists the names inside `math`, and which shows how to call `len`? *(`dir()`; `help()`)*
2. Give one reason to choose C instead of Python for a project.

## Common sticking points
- **PATH.** Use the phone-contacts picture: you can call "Ram" by name only if Ram is saved in your contacts. PATH is Windows' contacts list for commands. The `py` command is like a number you dial directly: it works even when the name is not saved.
- **`py` vs `python` vs `python3`.** Put one table on the wall of the lab: *Windows: `py` (always) or `python` (if on PATH). macOS and Linux: `python3`.* On Windows, `python3` may open the Store or fail; tell students not to use it there.
- **Old terminal window.** After a PATH fix, the open Command Prompt still has the old PATH. Always say "close it and open a new one".
- **Terminal vs Python prompt.** Students type terminal commands (`python hello.py`, `pip ...`) at `>>>`, or Python code at `C:\>`. Teach them to read the prompt first: `C:\>` or `$` = terminal; `>>>` = Python.
- **Hidden file extensions.** In Notepad, `hello.py` may be saved as `hello.py.txt`. Turn on *File name extensions* in File Explorer, or save from IDLE, which adds `.py` itself.
- **"Interpreted, so no compiler."** Use ConcepTest 4 as proof: if Python ran line by line with no compile step, `start` would print first. It does not.
- **Version numbers as decimals.** Read them aloud as "three, twelve" and "three, nine", not "three point one two".
- **`round(6.5)` gives `6`.** Do not spend long on the rule; the point of the example is *where to look* (help(), then docs.python.org).

## Assignment idea
**"My Python setup report"** (take-home or lab, 1 week)
1. Install Python on your own computer (or use the lab computer). Paste a screenshot of the version check, and write which command you used and why.
2. Write a script `my_week.py` with a comment on line 1 that prints: the hours in a week, the minutes in a week, and your monthly hostel or bus cost times 12. Run it in IDLE and from the terminal; paste both outputs.
3. Use `help()` on one built-in function not shown in the notes (for example `abs` or `max`). Copy the first lines and explain in two sentences what it does.
4. In 80-100 words: would you choose Python or C for a program that adds up a canteen's daily sales? Give two reasons.

**Rubric (10 marks):** correct version check and command explained (2); script runs, uses `print()` and a comment, outputs correct (3); both ways of running shown (1); `help()` used and explained correctly (2); language choice justified with two reasons from 1.6 (2).
