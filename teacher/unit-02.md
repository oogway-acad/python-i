# Unit 2: Data Types, Input/Output — Teacher Guide

## At a glance
**Hours:** 5 (five 60-minute sessions). Sessions 1 and 2 can run in a classroom with a projector. Sessions 3, 4 and 5 run in the computer lab, one student per machine if possible. Input, conversion and formatting are learned by typing and running, so do not move them to the classroom.

**Learning objectives**
1. Identify Python's character set and the five kinds of tokens.
2. Tell `int`, `float`, `complex`, `bool`, `str` and `None` apart with `type()`, and explain mutability.
3. Write valid identifiers and recognise keywords.
4. Use simple, multiple and chained assignment, and swap two values.
5. Read data with `input()`, convert it with `int()` and `float()`, and explain a ValueError.
6. Format output with `print()` (`sep`, `end`), f-strings and `format()`.
7. Explain what `eval()` does and judge when it is unsafe.

**Hardest ideas**
- **`input()` always returns a `str`.** Students see digits and believe they have a number (2.6 misconception).
- **Which converter to use.** `int()`, `float()` and `eval()` all "turn text into a number", but each accepts different text, and only one is unsafe (2.6, 2.8 table).
- **f-string format specs.** `{total:.2f}` packs three ideas into one small piece of text: the `f` prefix, the braces and the colon.

**Before Session 3: check the lab Python.** Run `python --version` on one lab machine. f-strings need 3.6 or newer. The error messages in the notes come from 3.12; older versions give shorter messages without the `~~~^~~~` markers (3.11+) or the "Did you mean" hints (3.10+). Tell students to read the **last line** of an error first.

**Language tip:** keep these on the board all week. *Type = the kind of value.* *Convert = make a new value of another type.* *Prompt = the question the program shows.* *Format = choose how a value looks.* *Evaluate = calculate.*

## Session plan

### Session 1 (60 min): Character set and core data types (2.1, 2.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" | Before you start |
| 5-10 | Hook: the momo bill with 3 plates fixed in the code; Figure 2.1 | The big picture |
| 10-20 | Mini-lecture: character, Unicode, case-sensitive; `ord("A")`, `ord("क")`, `chr(2325)` live; Figure 2.2; worked example "Sorting the characters of a line into groups" | 2.1 |
| 20-25 | 2.1 "Check yourself" Q1 (`ord("C")`): students show the answer on fingers or paper | 2.1 |
| 25-40 | Mini-lecture with `type()` live: `2 ** 100`, `0.1 + 0.2`, `3 + 4j`, `True + True`, `"25"` vs `25`, `None`; Figure 2.3 | 2.2 |
| 40-50 | Think-pair-share: worked example "Choosing data types for a student record". Pairs choose all six types before you reveal; then the 2.2 "Your turn" (momo order) | 2.2 |
| 50-55 | `city[0] = "P"` live; the mutable/immutable table | 2.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Tokens and variables (2.3, 2.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.2 "Check yourself" Q1 (six types) | 2.2 |
| 5-17 | Mini-lecture: token, Figure 2.4, `keyword.kwlist`, the five identifier rules; show the three broken names (`2nd_year`, `my-name`, `class`) | 2.3 |
| 17-25 | Pairs on paper: 2.3 "Check yourself" Q1, then Practice Q3 | 2.3, Q3 |
| 25-32 | Worked example "Breaking a statement into tokens"; then the "Your turn" `print("Momo", plates * 180)` (8 tokens) | 2.3 |
| 32-35 | "`print` is not a keyword": show `print = 5` and the error that follows | 2.3 misconception |
| 35-47 | Mini-lecture: variable, reference, Figure 2.5; the `Plates` NameError; dynamic typing; "Two names, one value" drawn as arrows | 2.4 |
| 47-55 | Worked example "Tracking a hostel student's balance": the class traces it before you show the output. Then 2.4 "Check yourself" Q1 in pairs | 2.4 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Assignment, input() and conversion (2.5, 2.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.4 "Check yourself" Q1 and Q2 | 2.4 |
| 5-15 | Students type `swap_temp.py`, then `a, b = b, a` at `>>>`; Figure 2.6 and the interactive page "Names and values" (the wrong swap); `shelf.py`; the three-seat "Your turn" | 2.5 |
| 15-22 | Students type and run `age.py` with 19, and read the last line of the error; Figure 2.7 | 2.6 |
| 22-28 | ConcepTest 1: vote, pair discussion, re-vote; then everyone runs it | 2.6 |
| 28-38 | `int()`, `float()`, `str()` at `>>>`; ValueError; students run worked example "A momo bill for any order" with 3 and 180.50, then with `two` | 2.6 |
| 38-50 | In-class activity: "Predict, then run" (see below) | 2.6, 2.8 |
| 50-55 | ConcepTest 2 | 2.6 |
| 55-60 | Exit ticket, Session 3. Homework: the `room_area.py` "Your turn" | |

### Session 4 (60 min, lab): print() and f-strings (2.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.6 "Check yourself" Q3 (`int("12.5")` vs `int(12.5)`) | 2.6 |
| 5-15 | `print_demo.py`: students predict each output line on paper, then run it; Figure 2.8; `\n` and `\t` | 2.7 |
| 15-27 | f-strings built up in four steps at `>>>` (see "Common sticking points"); then the `format()` method and the three-ways table | 2.7 |
| 27-33 | ConcepTest 3 | 2.7 |
| 33-45 | Worked example "Printing a canteen receipt": type, run, then change the item and price to their own canteen order. Fast students do the departure "Your turn" | 2.7 |
| 45-55 | Pairs write and run Practice Q10 (`result.py`); check with the marking points in "Answers" | Q10 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): eval() and safety; unit review (2.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.7 "Check yourself" Q1 (`AB` / `C*D`) | 2.7 |
| 5-15 | `eval()` at `>>>`: Figure 2.9, the examples, `eval("x = 5")`; then the 2.8 "Your turn" predictions | 2.8 |
| 15-20 | Students run worked example "A one-line calculator" (`calc.py`) with `3 * 180 + 2 * 120` | 2.8 |
| 20-28 | Security demo on the projector (see "Common sticking points"); the three rules and the `int()`/`float()`/`eval()` table | 2.8 security warning |
| 28-35 | ConcepTest 4 | 2.8 |
| 35-50 | Pairs: Practice Q15 (review the junior's billing script). Each pair runs its fixed program with 4 notebooks at 65.50 and must see `Rs 262.00` | Q15 |
| 50-55 | Exam preview: Q12 and Q14 marking points in "Answers" | Q12, Q14 |
| 55-60 | Exit ticket, Session 5; set the assignment | |

Keep each lecture segment to 15 minutes or less, followed by a vote, a pair task or typing. If a lab session runs late, set the "Your turn" box as homework, but do not cut the typing.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** The user types `5`. What does this print?
```python
n = input("n: ")
print(n * 3)
```
A. `15`  B. `555`  C. a TypeError  D. `5 5 5`
**Answer: B.** A: believes `input()` returns a number when digits are typed (2.6 misconception). C: remembers that `"19" + 1` fails and expects `*` to fail too; with a str and an int, `*` repeats the text. D: thinks repeating adds spaces, like `print()` with commas.

**ConcepTest 2.** The user types `12.5` for `x = input("x: ")`. Which expression gives the **int** `12`?
A. `int(x)`  B. `int(float(x))`  C. `float(x)`  D. `eval(x)`
**Answer: B.** A: mixes up `int(12.5)`, which cuts a number, with `int("12.5")`, which must read whole-number text and raises a ValueError. C: gives `12.5`, a float. D: thinks `eval()` always gives an int; it gives `12.5`, and its type depends on the text.

**ConcepTest 3.** What does this print?
```python
total = 541.456
print("Total:", f"Rs {total:.2f}")
```
A. `Total: Rs 541.45`  B. `Total: Rs 541.46`  C. `Total: Rs 541.456`  D. `Total: Rs {total:.2f}`
**Answer: B.** A: thinks `.2f` cuts like `int()`; it rounds. C: thinks `.2f` means "at least 2 decimals". D: thinks the braces are printed as text; that happens only when the `f` is missing.

**ConcepTest 4.** A quiz program in the college lab, used by every student, asks "What is 7 / 2?". Which line should read the answer?
A. `ans = eval(input())`  B. `ans = int(input())`  C. `ans = float(input())`  D. `ans = input() + 0`
**Answer: C.** A: "accepts more, so it is better" (2.8 misconception); any student could run code. B: `int()` cannot read `3.5`, so it raises a ValueError. D: thinks `+ 0` turns text into a number; it raises a TypeError (str + int).

## In-class activity
**"Predict, then run"** (12 min, Session 3, pairs)
Show these ten lines. For each, the pair writes the **value and type** (or the **error name**) *before* typing it at `>>>`. They then run all ten and circle their wrong predictions.

| # | Line | Expected result |
|---|---|---|
| 1 | `"7" * 3` | `'777'`, str |
| 2 | `int("7") * 3` | `21`, int |
| 3 | `"5" + "5"` | `'55'`, str |
| 4 | `int(" 25 ")` | `25`, int |
| 5 | `int(12.9)` | `12`, int (cuts, does not round) |
| 6 | `int("12.5")` | ValueError |
| 7 | `int(float("12.5"))` | `12`, int |
| 8 | `float("25")` | `25.0`, float |
| 9 | `int("2 + 3")` | ValueError |
| 10 | `eval("2 + 3")` | `5`, int |

Then ask: "Which of these would you use to read the number of plates? The price? Why not line 10?" Most mistakes are on lines 5, 6 and 9. Lines 9 and 10 prepare Session 5: `eval()` reads things `int()` refuses, and that is exactly the danger.

## Exit ticket
**Session 1**
1. Give the type of `"180"`, `180.0` and `None`.
2. Why does `0.1 + 0.2` not show exactly `0.3`? *(floats are stored in binary)*

**Session 2**
1. Is `total-marks` a valid identifier? Why not? *(`-` is read as minus)*
2. After `a = 10`, `b = a`, `a = 20`, what is `b`? *(10)*

**Session 3**
1. The user types `20` for `age = input()`. What is `type(age)`? *(str)*
2. Write one line that reads a price such as 180.50 as a number. *(`price = float(input("Price: "))`)*

**Session 4**
1. With `fare = 850`, write an f-string that shows `Fare: Rs 850.00`.
2. Output of `print(2026, 11, 27, sep="/")`? *(`2026/11/27`)*

**Session 5**
1. What does `eval("10 - 2 * 3")` return? *(4, int)*
2. In one sentence, why must `eval(input())` not be used in a shared program?

## Common sticking points
- **"I typed a number, so it is a number."** Compare `input()` with an SMS: digits in a message are still text until you copy them into the calculator. In the first lab, make students print `type()` of every `input()` they write. Rule for the wall: *convert on the same line* (`plates = int(input(...))`).
- **Choosing `int()`, `float()` or `eval()`.** Give one decision rule: *counting? `int()`. Measuring or money? `float()`. `eval()`? Not for reading input.* Stress the two faces of `int()`: on a number it cuts (`int(12.9)` → 12); on text it only *reads* whole-number text (`int("12.9")` fails). For "12.5" to 12, use `int(float(...))`.
- **eval security.** The `print("Your program is not safe!")` run in 2.8 can look like a joke. Make it real on the projector: run `calc.py` and type `__import__("os").listdir()`. It prints `Result:` and a list of the file names in the current folder. Say: "I wrote a calculator, and a stranger just looked inside my folder. The same kind of line could delete them." Do the demo yourself; do not ask students to try other expressions on lab machines. Analogy: `int()` lets a stranger use only your phone's calculator; `eval()` hands them the unlocked phone.
- **f-strings: build them in four steps** at `>>>` with `total = 541.5`: (1) `"Rs {total}"` (no `f`: braces print as text); (2) `f"Rs {total}"`; (3) `f"Rs {total:.2f}"`; (4) `f"Rs {3 * 180}"` (any expression). Read `{total:.2f}` aloud as "total, as a fixed-point number with 2 decimals".
- **Three f-string errors to show once.** Missing colon, `f"{total.2f}"`: SyntaxError. Missing dot, `f"{total:2f}"`: prints `541.500000` (2 is a width, not decimals). Formatting unconverted input, `f"{'541.5':.2f}"`: `ValueError: Unknown format code 'f' for object of type 'str'`. The last one is the `input()` problem again.
- **Rounding surprises.** `.2f` rounds, but `f"{2.675:.2f}"` shows `2.67`, for the same binary reason as `0.1 + 0.2` (2.2). If a student finds it, link it to 2.2 and move on.
- **Quotes at `>>>` but not from `print()`.** Practice Q11 explains it. Show `"Pokhara"` and `print("Pokhara")` side by side.
- **`print = 5` in IDLE.** The broken `print` stays until the Shell restarts. Use *Shell → Restart Shell* (Ctrl+F6).

## Assignment idea
**"Mobile recharge receipt"** (take-home or lab, 1 week)
Write `recharge.py`. It reads the customer's name, the phone number, the recharge amount (may have paisa) and the number of recharges this month. It prints a receipt with: a title line, the date joined with `sep="-"`, the amount and a 13% service charge with two decimals (f-strings), and the total.
- Submit the program, two sample runs (one with a decimal amount), and the error you get when you type `ten` for the count.
- In 60-100 words: why you chose each converter, why the phone number stays a `str`, and why you did not use `eval()`.

**Rubric (10 marks):** correct converters for each input (2); correct calculations (2); `sep`/`end` and f-strings with `.2f` used correctly (3); sample runs and the error shown (1); explanation of the type choices and the `eval()` risk (2).
