# Unit 1: Introduction to Python — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 1.1 What Python is | 25 min | Easy | "interpreted" and "high-level" as empty words | Name the feature behind each line |
| 1.2 History and Python 2 vs 3 | 30 min | Easy | reading versions as decimals (3.9 > 3.12) | Lab 2.7 vs laptop 3.12: decide |
| 1.3 Installing Python | 60 min | Medium | "command fails" = "not installed" (PATH) | Install, check, explain the command |
| 1.4 Running Python | 60 min | Medium | scripts do not show values; SyntaxError stops the whole file | My Python setup report |
| 1.5 Documentation | 20 min | Easy | going to forums before `help()` | Explain one built-in with `help()` |
| 1.6 Comparing Python | 35 min | Medium | "interpreted, so no compiler" | Python or C: two reasons |

**Needs from before:** basic computer use: operating system, file extensions such as `.pdf`, a browser. No programming. **Sets up:** Unit 2 (`print()`, variables, `int` and `str` met through `type()`), Unit 4 (indentation), Unit 5 (docstrings).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.1 What Python is

*25 min · Session 1 · Easy*

::: keyidea
Python is a free, high-level, general-purpose, interpreted language. Its simple syntax lets you solve real problems in a few lines.
:::

**Open with.** The Bhaktapur cooperative shop adds up 200 sales by hand every evening and often makes mistakes. A five-line program could do it in under a second. To write it, we need a language the computer can follow. Show Figure 1.1, the unit map.

**Board example.** Draw Figure 1.2: idea → source code → translator → machine instructions → CPU. Define compiler (whole program first) and interpreter (step by step). Run live: `print("Namaste, Python!")` and `24 * 7` (`168`). Then show `bill.py` (3 plates × Rs 180 → `Total: 540 rupees`). Students name the feature behind each line before you do: readable syntax, dynamic typing, little extra structure (no `main`, no semicolons).

**Ask the class.**

1. "Which feature lets you type `24 * 7` and see `168` at once?" → **interactive mode (the `>>>` prompt)**. "Interpreted" is close but not the point; push for the prompt.
2. "Python is high-level, so it runs directly on the CPU. True?" → **False: it needs a translator**. A "true" means they think high-level = closer to the hardware.
3. "We never wrote that `plates` is a whole number. Which feature is that?" → **dynamic typing**. Silence means the features table was memorised, not understood.

::: misconception
"Python is a toy language for beginners." Easy to learn does not mean weak. Name the real systems from the notes: Instagram's servers (Django) and many machine-learning systems.
:::

**Check before moving on.** "Give two features of Python, one line each." (any two from the features table, e.g. readable syntax; free and open source)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Copy `bill.py`, change it to 5 plates of chowmein at Rs 150, and next to each line write the Python feature it shows. *Rubric (5): program correct (2), output stated (1), two features correctly linked to lines (2).*
- **Stretch:** Practice Q12, the "applications" paragraph only: four uses, each with an example from the notes.

**Use.** Notes 1.1, Figures 1.1–1.2, features table · Exam: Q1, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2 History and Python 2 vs 3

*30 min · Session 1 · Easy*

::: keyidea
Guido van Rossum started Python in 1989 at CWI. Python 3 (2008) was **not backward compatible**; Python 2 reached end of life on 1 January 2020. Always use Python 3.
:::

**Open with.** "Is Python named after a snake?" No: after the BBC comedy *Monty Python's Flying Circus*. Guido wanted a name that was short, unique and slightly mysterious.

**Board example.** Draw the Figure 1.3 timeline: 1989 start · 1991 first release 0.9.0 · 2000 Python 2.0 · 2001 PSF · 2008 Python 3.0 · 2020 Python 2 end of life · 2025 Python 3.14. Then show the Python 2 vs 3 table (`print`, `7 / 2`, text) and the `print "Hello"` SyntaxError. Tell students to read the **last** line of an error first. Then work "Reading a version number": `2.7.18` vs `3.12.3` → split major.minor.micro, compare major, check support, use the laptop.

**Ask the class.**

1. ConcepTest 1: "Newest: A `3.9.6` B `3.12.3` C `3.8.10` D `2.7.18`?" → **B**. A: reads it as a decimal. C: looks at the last number. D: thinks 2.7 is "the stable one".
2. "Why does `print "Hi"` fail in Python 3?" → **`print` is a function in Python 3; it needs brackets**. "Typo" means they missed the Python 2 vs 3 change.
3. "A tutorial needs 3.10 or newer; you have 3.9.6. OK?" → **No: 9 < 10, so install a newer Python 3**. "Yes" is the decimal mistake again.

::: misconception
"3.9 is newer than 3.12 because 9 is bigger." Read versions aloud as "three, twelve" and "three, nine", never "three point one two". The parts are separate whole numbers.
:::

**Check before moving on.** "Oldest first: Python 3.0, PSF founded, Python 2 end of life, first public release." (first release 1991, PSF 2001, Python 3.0 2008, end of life 2020)

**Assign.**

- **Easy:** Practice Q2, Q6.
- **Core:** Practice Q8 (history, 5 marks). *Rubric: the five marking points in Answers, 1 mark each (Guido/CWI/name; 0.9.0 and 1.0; 2.0 and PSF; 3.0 and end of life; BDFL, Steering Council, yearly releases).*
- **Stretch:** Explain to a senior, in 80 words, why their Python 2 notes will mislead first-years: use `print` and `7 / 2` as evidence.

**Use.** Notes 1.2, Figure 1.3, Python 2 vs 3 table · Exam: Q2, Q6, Q8, Q14(c).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3 Installing Python

*60 min · Session 2 (lab) · Medium*

::: keyidea
Download Python 3 only from python.org, put it on PATH, and **always** check with `python --version`, `python3 --version` or `py --version`. Installed is not the same as "can be found".
:::

**Open with.** Dry-run the Windows route on one lab machine days before, as a student account: install permission, internet speed for Route A, Store alias, frozen machines. Route A (install manager) is untested on real Windows for these notes. If it gives trouble, use Route B for the whole lab. In class, define on the board: *PATH = the list of folders Windows looks in*, *terminal = the window where you type commands*.

**Board example.** Figure 1.4 (python.org → your system → terminal → check the version). Show your chosen route. Everyone stops at the check, in a **new** Command Prompt: `python --version`, `py --version`. Then fix broken machines live with the Sita example: Store opens → `py --version` works → Python is installed, PATH is missing → use `py`, or Modify and add to PATH → reopen the terminal and check again. Wall table: *Windows `py` or `python`; macOS and Linux `python3`*.

**Ask the class.**

1. ConcepTest 2: "`python --version` opens the Microsoft Store. Most likely?" → **installed but not on PATH; try `py --version`**. "Not installed" equates failure with absence; "type `python3`" carries the Linux command to Windows.
2. "Arjun's Ubuntu says `Command 'python' not found`. Next?" → **`python3 --version`**; a `Python 3.x` line confirms it.
3. "You fixed PATH but `python` still fails in the same window. Why?" → **a terminal reads PATH only when it starts; open a new one**.

::: misconception
"The command does not work, so Python is not installed." Use the phone-contacts picture: you can call Ram by name only if he is saved. PATH is Windows' contacts list; `py` is dialling the number directly.
:::

**Check before moving on.** "In your own words, what is PATH? Which command checks Python on your lab computer?" (folders searched for commands; the route's command, e.g. `py --version`)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q11 (install steps, either route). *Rubric: the five marking points in Answers, 1 mark each.*
- **Stretch:** Practice Q14(a): diagnose and advise, with reasons.

**Use.** Notes 1.3, Figure 1.4 · Exam: Q5, Q11, Q14(a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.4 Running Python

*60 min · Session 3 (lab) · Medium*

::: keyidea
Interactive mode shows values itself; script mode keeps code but shows only what you `print()`. Either way Python **compiles to bytecode**, then the PVM runs it.
:::

**Open with.** "Interactive mode is a conversation; script mode, a posted letter." Live: `150 + 250`, `"Kathmandu".upper()`, `exit()`; then `hello.py` from the terminal. Prompts: `C:\>` or `$` = terminal, `>>>` = Python.

**Board example.** `mess_fee.py` in IDLE: three `print()` lines (Rs 4,500 × 1, 6, 12), save, F5 → `4500`, `27000`, `54000`. Figure 1.5: source → compiler → bytecode → PVM → output. A SyntaxError stops at the compiler; dividing by zero shows in the PVM.

**Ask the class.**

1. ConcepTest 3: "`sum.py` holds only `150 + 250`. Output?" → **nothing**. `400` expects the REPL's echo. *Test it* before re-voting.
2. ConcepTest 4: "`print("start")` then `print "end"`?" → **only a SyntaxError; nothing prints** (checked on 3.12). "`start`, then error": thinks lines are checked singly.
3. "Checking `"ram".upper()`; a lab to submit: which mode?" → **interactive; script**.

::: misconception
"My script shows nothing, so Python is broken." It holds only bare expressions. Also watch for `>>>` pasted into scripts and `hello.py.txt` from Notepad.
:::

**In-class activity (10 min, pairs: "Lab doctor").** Five symptom cards; cause and fix: Store opens · "not recognized" just after install · `python hello.py` at `>>>` · `>>> print("hi")` in a script · Ubuntu `python` not found. (*PATH/use `py`; new terminal; `exit()` first; delete `>>>`; `python3`*)

**Check before moving on.** "Two steps when Python runs a file?" (compile to bytecode; the PVM runs it)

**Assign.**

- **Easy:** Practice Q3, Q7.
- **Core:** "My Python setup report": version check explained; `my_week.py` (comment, hours and minutes in a week, monthly cost × 12) run in IDLE and terminal; `help()` on a new built-in; Python or C for canteen sales. *Rubric (10): version check (2), script (3), both runs (1), `help()` (2), language choice (2).*
- **Stretch:** Practice Q9 or Q13.

**Use.** Notes 1.4, Figure 1.5, interactive vs script table · Exam: Q3, Q7, Q9, Q13, Q14(b).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5 Documentation

*20 min · Session 4 · Easy*

::: keyidea
`help()` and `pydoc` give a quick summary, `dir()` lists what is available, and docs.python.org gives the complete, official detail.
:::

**Open with.** The `round()` mystery, live: `round(7.5)` → `8`, `round(6.5)` → `6`. "Is Python wrong?" Do not explain the rule yet. The point is *where to look*.

**Board example.** Follow Figure 1.6. `help(round)`: useful, but silent on halves. Then docs.python.org → Library Reference → Built-in Functions → `round()`: exact halves go to the **even** choice. Then `help(len)` (read the call line `len(obj, /)`), `import math`, `"sqrt" in dir(math)` → `True`, `math.sqrt(144)` → `12.0`. Mention `py -m pydoc math.sqrt` (Windows) and `python3 -m pydoc -b` for a browser view.

**Ask the class.**

1. "Which tool lists the names inside `math`, and which shows how to call `len`?" → **`dir()`; `help()`**. Swapped answers mean they learned two names, not two jobs.
2. "Comment or docstring: which does `help()` show?" → **docstring**. Python ignores comments; it stores docstrings.
3. "Where did we find why `round(6.5)` is `6`?" → **docs.python.org: round half to even**. "help()" means they did not notice it was silent.

::: misconception
"Forums are the fastest way to learn." Forum answers are often old (even Python 2) or wrong. Make `help()` the first reflex and docs.python.org the second: both match your version. Do not spend long on the rounding rule itself.
:::

**Check before moving on.** "You have no internet. How do you learn what `round()` does?" (`help(round)` in interactive mode, or `pydoc`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Use `help()` on one built-in not in the notes (e.g. `abs` or `max`). Copy the first lines and explain in two sentences what it does. *Rubric (4): `help()` used correctly (1), call line explained (1), purpose explained correctly (2).*
- **Stretch:** Practice Q14(d): offline help for `round()`, naming three tools.

**Use.** Notes 1.5, Figure 1.6 · Exam: Q4, Q14(d).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.6 Comparing Python

*35 min · Session 4 · Medium*

::: keyidea
C and C++ trade ease for speed, Java trades some ease for safety in big systems, and Python trades some speed for simplicity. No language is "best": match the project to the language.
:::

**Open with.** Hello World in C, Java and Python side by side. C needs `#include`, `main`, braces and semicolons; Java needs a class too; Python needs one line. Same output.

**Board example.** Figure 1.7: C/C++ source → machine code; Java → bytecode → JVM; Python → bytecode → PVM. Then the missing indent under `if 5 > 3:` → `IndentationError`. Then `x = 10`, `type(x)` → `int`; `x = "ten"`, `type(x)` → `str` (Java refuses this before running). Build the comparison and advantages/disadvantages tables on the board from student answers.

**Ask the class.**

1. "Python is interpreted, so it has no compiler. True?" → **False: it compiles to bytecode, which the PVM interprets**. Recall ConcepTest 4 as proof.
2. "Fastest possible program on a small device with little memory: Python or C?" → **C**: machine code, manual memory. "Python" means they weigh ease over the stated need.
3. "Why does `x = 10` then `x = "ten"` work in Python but not Java?" → **Python is dynamically typed: the type belongs to the value**.

::: misconception
"One language is best." Think-pair-share on the Lalitpur company; students choose before you reveal: survey script → Python (writing time matters), 3D game at 60 frames per second → C++ (speed, memory control), banking system with 40 developers → Java (static typing).
:::

**Check before moving on.** "Give one reason to choose C instead of Python." (faster for heavy calculations, or uses less memory)

**Assign.**

- **Easy:** Exit question as homework: what goes wrong if you forget to indent under an `if` in Python, and why not in C?
- **Core:** Practice Q10 (Python vs C, five headings). *Rubric: 1 mark per correctly compared heading (translation, typing, blocks, length, speed/memory).*
- **Stretch:** In 80-100 words: Python or C for adding up a canteen's daily sales? Two reasons from 1.6.

**Use.** Notes 1.6, Figure 1.7, comparison table, advantages and disadvantages table · Exam: Q10, Q12.
