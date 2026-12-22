# Unit 4: Control Statements — Teacher Guide

## At a glance
**Hours:** 7 (seven 60-minute sessions). Sessions 1, 3 and 6 can run in a classroom with a projector. Sessions 2, 4, 5 and 7 run in the computer lab, one student per machine if possible. In this unit, students learn loops by typing and running them. Do not move the lab sessions to the classroom.

**Learning objectives**
1. Write `if`, `if-else`, `if-elif-else` and nested `if` with correct indentation.
2. Write `while` loops for counting, sentinel input and validation, and stop an infinite loop.
3. Use `for` with `range()` (including negative steps) and strings, and nested loops for patterns.
4. Trace a loop with a trace table and predict its exact output.
5. Explain `break`, `continue`, `pass`, `assert` and `return`, and choose the right one.
6. Write the classic programs: even/odd, largest of three, grade, leap year, digit sum, factorial, Fibonacci, prime, table.

**Hardest ideas**
- **Only the first true branch runs.** Students write ladders in the wrong order, or use separate `if`s where they need `elif` (both 4.1 misconceptions).
- **When a loop stops.** Two mistakes: `range()` includes `stop`, and `while` checks its condition all the time. A trace table fixes both (4.2).
- **`break`, `continue` and the loop `else`.** Students think `continue` ends the loop and that `else` belongs to the `if` (4.3, Figure 4.7).

**Before Session 4: check Ctrl+C in the lab.** Open IDLE on one lab machine, run `forever.py` (4.2, "Infinite loops") and press Ctrl+C in the Shell window. If it does not stop the loop, use *Shell → Restart Shell* (Ctrl+F6) and teach that instead. Also check the lab's Python version with `python --version`. The error messages in the notes come from Python 3.12. Older versions give shorter messages. For example, the "Maybe you meant '=='" hint in 4.1 does not appear before 3.10. Tell students to read the **last line** of an error first, as the notes say.

**Language tip:** write these plain meanings on the board and keep them up all week. *Condition = a True/False question.* *Block = the indented lines under a colon.* *Iteration = one turn of the loop.* *Sentinel = the "stop" value.* *Trace = run the code by hand on paper.*

## Session plan

### Session 1 (60 min): Indentation, if, if-else, the elif ladder (4.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" (`17 % 5`, `and`, `input()` type) | Before you start |
| 5-10 | Hook: the Butwal college with 500 students (choose and repeat); Figure 4.1 | The big picture, Figure 4.1 |
| 10-22 | Mini-lecture: control statement, condition, block; the two indentation rules; run `vote.py` live to show the IndentationError; `discount.py` with 1250 and then 800 | 4.1, Figure 4.2 |
| 22-30 | `even_odd.py`; `=` vs `==` on the board; Figure 4.3 ("exactly one block runs") | 4.1 if-else, Figure 4.3 |
| 30-40 | Worked example "Grade calculator": students trace 72 and 35 before you show step 5 | 4.1, Figure 4.4 |
| 40-48 | ConcepTest 1: vote, pair discussion, re-vote; then show `two_ifs.py` | 4.1 misconceptions |
| 48-55 | Think-pair-share: put `if marks >= 40` first in `grade.py`. What does 92 get? | 4.1 misconception 1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Nested if, leap year, conditional expression (4.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.1 "Check yourself" Q1 and Q2 | 4.1 |
| 5-15 | Students type `grade.py` and run it with 80, 79, 40 and 39 (the boundaries). Then they delete the indentation on one line and read the error | 4.1 |
| 15-25 | Live demo: `largest.py` (nested) and then `largest2.py` (`and`). Students run both with 12, 45, 30 | 4.1 Nested if |
| 25-37 | Worked example "Leap year": students predict 2024, 1900 and 2000 before running; then the one-line condition (step 5) | 4.1 Leap year |
| 37-42 | Conditional expression at `>>>`; Practice Q6 in pairs | 4.1, Q6 |
| 42-55 | "Your turn" cinema ladder (age 65). Fast pairs do "Check yourself" Q3 (four numbers) | 4.1 Your turn |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): while loops and trace tables (4.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q7 (find two errors) | Q7 |
| 5-12 | Hook: the 200-line multiplication table; loop, iteration, body, loop variable | 4.2 |
| 12-22 | Mini-lecture: `while`, Figure 4.5, start-test-update in `count.py`. Ask "how many times does the body run?" | 4.2, Figure 4.5 |
| 22-32 | Build the `sum_n.py` trace table on the board together, one row at a time. Stress the last "False" row. Check it on the interactive page "Loop tracer" | 4.2 Trace tables |
| 32-40 | ConcepTest 2 (a trace): vote, pair discussion, re-vote | 4.2 misconception 2 |
| 40-52 | Worked example "Sum of digits": students fill the trace table for 4725 in pairs before you show it. Then the "Your turn" reverse of 472 | 4.2 Sum of digits |
| 52-55 | Sentinel loops: `sales.py` on the projector. Why two `input()` lines? | 4.2 Sentinel loops |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Sentinels, validation, infinite loops, for and range() (4.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.2 "Check yourself" Q3 (forgot `num = num // 10`) | 4.2 |
| 5-15 | Students type and run `sales.py` and `valid_marks.py`. Try 120, -5, 85 | 4.2 Sentinel, Input validation |
| 15-22 | Everyone runs `forever.py` and stops it with Ctrl+C (or Restart Shell). Then they add `count += 1` | 4.2 Infinite loops |
| 22-32 | `for` and `range()`: Figure 4.6; students type every `list(range(...))` line at `>>>`, including `range(5, 1)` and step 0. Before each Enter, they say the answer to their neighbour | 4.2, Figure 4.6, range table |
| 32-40 | ConcepTest 3 (negative step): vote, then each student *tests it* before the re-vote | 4.2 misconception 1 |
| 40-52 | Worked example "Multiplication table": run it, then change it to print only up to 5, then to count down from 10 | 4.2 Multiplication table |
| 52-55 | 4.2 "Check yourself" Q1 (`range(3, 15, 4)`) | 4.2 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): Strings, factorial, Fibonacci, nested loops (4.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q3 (`range(10, 0, -3)`) | Q3 |
| 5-13 | `vowels.py`: students change the word to their own name or district | 4.2 Looping over a string |
| 13-25 | `factorial.py` (why `fact = 1`, not 0? try it) and `fibonacci.py` (`end=" "`, `a, b = b, a + b`) | 4.2 Factorial and Fibonacci |
| 25-40 | Nested loops: `triangle.py` with its trace table; then the class predicts `patterns.py` before running it | 4.2 Nested loops |
| 40-50 | Pairs: change one line of `triangle.py` to make a 5-row triangle, then a triangle of `#`, then the inverted one. Fast pairs do `pyramid.py` | 4.2 Nested loops |
| 50-55 | Board: fill the while-vs-for table from student answers (cover the notes) | 4.2 Choosing between while and for |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min): break, continue, loop else, prime check (4.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.2 "Check yourself" Q2 (why `while` for a sentinel) | 4.2 |
| 5-17 | Mini-lecture: the answer-sheet hook; jump statements; Figure 4.7; `break_demo.py` beside `continue_demo.py` ("one word different") | 4.3, Figure 4.7 |
| 17-23 | `shop_bill.py`: compare it with `sales.py` (one `input()`, `while True` + `break`) | 4.3 break |
| 23-30 | ConcepTest 4: vote, pair discussion, re-vote | 4.3 misconception 1 |
| 30-42 | Worked example "Prime check with break and for-else": students trace 21 and 13 in pairs; point at where the `else` lines up (under `for`) | 4.3 Loop else |
| 42-55 | In-class activity: "PIN machine" Parsons puzzle (see below) | 4.3 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min, lab): pass, assert, return; unit review (4.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.3 "Check yourself" Q1 (continue, then break) | 4.3 |
| 5-15 | Students run `plan.py`, then delete `pass` and read the error. Then `pass_vs_continue.py`: predict, then run | 4.3 pass |
| 15-25 | `assert` at `>>>` with 85 and 105; then try the bracket mistake `assert(marks < 100, "x")` and read the SyntaxWarning | 4.3 assert, misconception 2 |
| 25-35 | `square.py`, then `is_prime.py` (why does it print from 2?) | 4.3 return |
| 35-40 | 4.3 "Your turn" (not multiples of 3) | 4.3 Your turn |
| 40-55 | Exam practice in pairs: Practice Q16 (prime trace for 15 and 7) or Q12 (digit trace for 506); check against the marking points in "Answers" | Q12, Q16, Answers |
| 55-60 | Exit ticket, Session 7; set the assignment | |

Keep each lecture segment to 15 minutes or less, and follow it with a vote, a trace on paper or typing at the machine. If a lab session runs late, set the "Your turn" box as homework. Do not cut the typing.

## ConcepTests

**ConcepTest 1.** What does this print?
```python
x = 15
if x > 10:
    print("big")
if x > 5:
    print("medium")
else:
    print("small")
```
A. `big`  B. `big` then `medium`  C. `big`, `medium`, `small`  D. `medium`
**Answer: B.** (Checked on Python 3.12.) A: reads the two `if`s as one ladder, so only the first true branch runs (4.1 misconception 2). C: thinks every printed line runs, or that `else` belongs to both `if`s. D: thinks the later test replaces the earlier one.

**ConcepTest 2.** What does this print?
```python
n = 1
total = 0
while n < 10:
    n = n * 2
    total += n
print(n, total)
```
A. `8 14`  B. `16 30`  C. `16 14`  D. The loop never ends.
**Answer: B.** A: believes `n` can never go past 10, the limit in the condition. C: believes the loop stops the moment `n` becomes 16, so `total += n` is skipped. The condition is checked only at the top (4.2 misconception 2). D: thinks `n * 2` does not change `n`, or has confused this loop with `forever.py`. Ask students to show it with a trace table: n is 2, 4, 8, 16; total is 2, 6, 14, 30.

**ConcepTest 3.** What does `for i in range(10, 2, -2): print(i, end=" ")` print?
A. `10 8 6 4`  B. `10 8 6 4 2`  C. nothing  D. `2 4 6 8`
**Answer: A.** B: includes the stop value (4.2 misconception 1). C: thinks `start` must always be smaller than `stop`. That is true only for a positive step, as with `range(5, 1)`. D: thinks a range always counts upwards from the smaller number.

**ConcepTest 4.** What does this print?
```python
for n in range(1, 6):
    if n == 3:
        continue
    if n == 5:
        break
    print(n, end=" ")
else:
    print("done")
```
A. `1 2 4`  B. `1 2 4 done`  C. `1 2`  D. `1 2 4 5`
**Answer: A.** B: thinks the loop `else` always runs, or that it belongs to the `if`. In fact `break` skips it (4.3, loop else). C: thinks `continue` ends the loop (4.3 misconception 1). D: thinks `break` lets the current iteration finish.

## In-class activity
**"PIN machine": a Parsons puzzle** (13 min, Session 6, pairs)
Give each pair these 9 lines, cut up or listed in this mixed order with **no indentation**. Add one extra line they must not use.
```text
print("Card blocked.")        print("Wrong PIN.")        else:
for attempt in range(3):      break                      PIN = 4321
if entered == PIN:            print("Welcome!")          entered = int(input("PIN: "))
EXTRA: continue
```
Task: the ATM gives 3 tries. Arrange the lines **with the correct indentation**, so that a right PIN prints `Welcome!` and stops, and 3 wrong PINs print `Card blocked.`. Then write the output for the inputs 1111, 2222, 3333.

**Expected output:**
```python
PIN = 4321
for attempt in range(3):
    entered = int(input("PIN: "))
    if entered == PIN:
        print("Welcome!")
        break
    print("Wrong PIN.")
else:
    print("Card blocked.")
```
For 1111, 2222, 3333 it prints `Wrong PIN.` three times and then `Card blocked.`. For 1111 and then 4321 it prints `Wrong PIN.` and then `Welcome!`, and the `else` is skipped. `continue` is the extra line. Call 2-3 pairs to the board. The usual wrong answer puts `else` under the `if`; ask "then what prints after 3 wrong tries?" This prepares students for Practice Q16 and the "Connections" example of a bank PIN check.

## Exit ticket
**Session 1**
1. With `marks = 55`, what does `grade.py` print? Which conditions are tested? *(C; tests `>= 80`, `>= 65`, `>= 50`)*
2. What is the difference between `=` and `==`?

**Session 2**
1. Is 1900 a leap year? Which line of `leap.py` decides it? *(No; `elif year % 100 == 0`)*
2. Write `"pass" if marks >= 40 else "fail"` as an `if-else`.

**Session 3**
1. Name the three parts of a counting `while` loop. *(start, test, update)*
2. Trace `digit_sum.py` for 306 (num, digit, total). *(total 9)*

**Session 4**
1. Write the `range()` call that gives 5, 4, 3, 2, 1. *(`range(5, 0, -1)`)*
2. How do you stop a program stuck in a loop?

**Session 5**
1. In `triangle.py`, how many times does `print("*", end=" ")` run in total for 4 rows? *(10)*
2. Why does `fact` start at 1?

**Session 6**
1. When does a loop's `else` run? *(only when the loop ends without `break`)*
2. Output of `break_demo.py` if `n == 4` becomes `n == 6`? *(`1 2 3 4 5 | loop over`)*

**Session 7**
1. Give one place to use `pass` and one place to use `assert`.
2. Why must you not use `assert` to check user input? *(removed by `-O`; crashes instead of asking again)*

## Common sticking points
- **Indentation.** Students mix tabs and spaces, or indent with 2 spaces on one line and 4 on the next. In the lab, tell them to let IDLE indent after the colon and to use Backspace to end a block. On the board, draw a box around each block: "everything inside the box belongs to the `if`".
- **Ladder order.** Use the sieve picture: the first hole that fits takes the ball, and the ball never sees the later holes. So the smallest hole (strictest condition, `>= 80`) must come first.
- **Off by one in `range()`.** Read `range(1, 11)` aloud as "from 1, *stop before* 11". Count the items in the 4.2 table with the class. Do not use "up to".
- **"The condition is always watching."** Students picture `while` as a sensor that is always on. Say it is a gate at the top of the loop: Python looks only when it comes back to the gate. ConcepTest 2 is the proof.
- **Sentinel added to the total.** Students put `total += sale` after the second `input()`, so the 0 is added and the first sale is lost. Ask them to trace `sales.py` with 180, 0.
- **Nested loops.** Use a clock: the minute hand (inner loop) goes all the way round for each step of the hour hand (outer loop). Make the class fill the `triangle.py` table before they run any pattern.
- **`continue` in a `while` loop.** If the update is placed after `continue`, the loop never ends (4.3 continue). Show it once, and let students stop it with Ctrl+C.
- **Loop `else` alignment.** Use colour on the board: the `for` and its `else` in the same colour at the same column.
- **`return` outside a function.** Some students copy `return` into a loop to "stop" it and get `SyntaxError: 'return' outside function`. Use `break` in a loop and `return` in a function. Unit 5 covers functions properly.

## Assignment idea
**"Number explorer" menu program** (take-home or lab, 1 week)
Write `explorer.py`. It shows this menu again and again until the user chooses 0:
`1 = multiplication table, 2 = prime check, 3 = sum of digits, 4 = star triangle, 0 = exit`.
- For a choice that is not 0-4, print `Invalid choice` and show the menu again.
- Each option reads its own number and prints the result. The prime check must handle 0 and 1.
- Submit: the program; a sample run that uses every option and one invalid choice; a trace table for option 3 with your own roll number as input; and 60-100 words that name each control statement you used and why you chose it.

**Rubric (10 marks):** menu repeats and exits correctly with `while`/`break` or a sentinel (2); invalid choice handled (1); options 1-4 give correct output, including prime for 0, 1 and 2 (4); trace table correct (2); explanation names the statements and justifies the choices (1).
