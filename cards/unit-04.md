# Unit 4: Control Statements — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 4.1a Blocks, if and if-else | 30 min | Easy | indentation; `=` vs `==` | Fix and write even/odd programs |
| 4.1b The if-elif-else ladder | 30 min | Medium | ladder order; separate `if`s vs `elif` | Cinema ticket ladder |
| 4.1c Nested if, leap year, conditional expression | 60 min | Medium | the leap-year exception order | Leap year program, explained |
| 4.2a while loops and trace tables | 60 min | Medium | "the condition is always watching" | Digit sum with trace table |
| 4.2b Sentinels, validation, infinite loops | 25 min | Medium | sentinel added to the total | Count and average until 0 |
| 4.2c for and range() | 35 min | Easy | off by one: `stop` is not included | `range()` predictions and tables |
| 4.2d Strings, factorial, Fibonacci, nested loops | 60 min | Hard | inner loop runs fully per outer step | Star and number triangles |
| 4.3a break, continue, loop else | 60 min | Hard | "`continue` ends the loop"; `else` alignment | Prime check with for-else |
| 4.3b pass, assert, return | 60 min | Medium | `assert(...)` with brackets; `assert` for input | Explain all five statements |

**Needs from before:** Unit 1 indentation; Unit 2 `input()`, `int()`, `print()` with `end`; Unit 3 `%`, `//`, `+=`, relational and Boolean operators. **Sets up:** Unit 5 (functions with `def` and `return`, `for` over lists, recursive factorial and Fibonacci); Units 6 and 7 loop over tuples, dictionaries and file lines.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1a Blocks, if and if-else

*30 min · Session 1 · Easy*

::: keyidea
A block is the indented lines under a colon. `if` runs its block only when the condition is `True`; `if-else` runs **exactly one** of two blocks.
:::

**Open with.** A college in Butwal has 500 students: the program must **choose** a grade and **repeat** 500 times. Show Figure 4.1. Then the Kathmandu bus fare: Rs 30, half for students with ID. Python must choose.

**Board example.** Run `vote.py` live with the `print` not indented; read the last line: `IndentationError: expected an indented block`. Then `discount.py` with `bill = 1250` (pays Rs 1125) and with `800` (only `Amount to pay: Rs 800`). Finish with `even_odd.py` and Figure 4.3.

**Ask the class.**

1. "In `discount.py` with 800, does the last `print` run?" → **yes, it is not indented, so it is outside the block**. "No" means they think every line after `if` belongs to it.
2. "Why does `if n % 2 = 0:` fail?" → **`=` assigns, `==` compares; Python gives a SyntaxError**. Silence means they read both as "equals".
3. "In `if-else`, can both blocks run?" → **no: exactly one, never both, never neither**.

::: misconception
Mixing tabs and spaces, or 2 spaces on one line and 4 on the next. Let IDLE indent after the colon and use Backspace to end a block. On the board, draw a box round each block: "everything in the box belongs to the `if`".
:::

**Check before moving on.** "What is the difference between `=` and `==`?" (`=` assigns a value; `==` compares two values)

**Assign.**

- **Easy:** Practice Q7 (find two errors), Q8 (`n & 1` even/odd).
- **Core:** Write a program that reads a number and prints whether it is positive or not, then a second one for even or odd. Delete one indent and copy the error's last line. *Rubric: correct `if-else` (2), `==` used (1), error read correctly (1).*
- **Stretch:** Explain, with `discount.py`, why `bill // 10` gives 10% in whole rupees.

**Use.** Notes 4.1, Figures 4.1–4.3 · Exam: Q7, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1b The if-elif-else ladder

*30 min · Session 1 · Medium*

::: keyidea
Python tests a ladder top to bottom and runs the block of the **first** true condition only. So put the strictest condition first.
:::

**Open with.** The sieve picture: the first hole that fits takes the ball, and the ball never sees the later holes. The smallest hole (`>= 80`) must come first.

**Board example.** `grade.py` with Figure 4.4 (A 80+, B 65–79, C 50–64, D 40–49, F below 40). Students trace 72 and 35 before you show it: 72 fails `>= 80`, passes `>= 65`, so B, and the rest are skipped. `elif marks >= 65` already means "65 to 79". One `print` after the ladder.

**Ask the class.**

1. ConcepTest 1: `x = 15`, then `if x > 10: print("big")`, a separate `if x > 5: print("medium")` with `else: print("small")`. → **`big` then `medium`**. Only `big` means they read two `if`s as one ladder; `small` too means they think `else` belongs to both.
2. "Put `if marks >= 40` first. What does 92 get?" → **D**. Anything else means they think all tests are checked.
3. "With `marks = 55`, which conditions are tested?" → **`>= 80`, `>= 65`, `>= 50`; grade C**.

::: misconception
"Several `if`s are the same as one `if-elif` ladder." Run `two_ifs.py` (92 prints `A` and `B`). Change the second `if` to `elif`: only `A`. Use `elif` when the choices exclude each other.
:::

**Check before moving on.** "`x = 7`: `if x > 5` A, `elif x > 3` B, `else` C. What prints?" (only `A`; `x > 3` is never checked)

**Assign.**

- **Easy:** Practice Q9 (ladder: syntax, flowchart, example).
- **Core:** The "Your turn" cinema in Pokhara: Rs 200 under 12, Rs 250 at 60 or more, Rs 400 otherwise. Give the output for age 65. *Rubric: correct ladder order (2), `else` for the last case (1), output `Ticket price: Rs 250` (1).*
- **Stretch:** Reorder `grade.py` badly on purpose and find two marks that get the wrong grade.

**Use.** Notes 4.1, Figure 4.4, decision table · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1c Nested if, leap year, conditional expression

*60 min · Session 2 (lab) · Medium*

::: keyidea
A nested `if` asks a second question only after the first answer. A conditional expression, `value1 if condition else value2`, is a one-line choice of a **value**.
:::

**Open with.** Students type `grade.py` and run it with the boundaries 80, 79, 40 and 39. Then they delete one indent and read the error.

**Board example.** `largest.py` (nested) then `largest2.py` (`and` ladder); both give 45 for 12, 45, 30. Then `leap.py`: test 400 first, then 100, then 4, then `else`. Students predict 2024 (leap), 1900 (not), 2000 (leap) before running. Show the one-line rule: `(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`.

**Ask the class.**

1. "Is 1900 a leap year? Which line decides it?" → **No; `elif year % 100 == 0`**. "Yes" means they stopped at "divisible by 4".
2. "`age = 16`; what is `"adult" if age >= 18 else "minor"`?" → **`'minor'`**. Wrong means they read the value before `if` as always chosen.
3. "Largest of four: nested or `and` ladder?" → **the `and` ladder: easier to read and extend**; nested needs three levels.

::: misconception
Testing "divisible by 4" first in `leap.py`. Then 1900 is caught as a leap year and the century test is never reached. It is the same ladder-order rule: the most special case (400) goes first.
:::

**Check before moving on.** "Write `"pass" if marks >= 40 else "fail"` as an `if-else`." (`if marks >= 40:` result = "pass", `else:` result = "fail")

**Assign.**

- **Easy:** Practice Q6 (conditional expression).
- **Core:** Practice Q10: leap year program with the logic explained. *Rubric (5): rule stated (1), `int(input())` (1), conditions in the right order (2), sample output (1).*
- **Stretch:** 4.1 "Check yourself" item 3: largest of four with `and`; say which version you prefer and why.

**Use.** Notes 4.1 (Nested if, Leap year, Conditional expression) · Exam: Q6, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2a while loops and trace tables

*60 min · Session 3 · Medium*

::: keyidea
A `while` loop repeats while its condition is `True`, checked only at the **top** of each iteration. A counting loop needs a start, a test and an update.
:::

**Open with.** The multiplication table of 7 takes ten `print` lines; the tables of 1 to 20 take 200. A loop does it in three. Define loop, iteration, body, loop variable.

**Board example.** `count.py` with Figure 4.5 (start, test, update; body runs 5 times). Build the `sum_n.py` trace table one row at a time; stress the last row: `i = 5`, `5 <= 4` False, `Sum = 10`. Check it on the Loop tracer page. Then `digit_sum.py` for 4725: digits 5, 2, 7, 4; total 18.

**Ask the class.**

1. ConcepTest 2: `n = 1; total = 0; while n < 10: n = n * 2; total += n`, print both. → **`16 30`**. `8 14` means they think `n` cannot pass 10; `16 14` means they think the loop stops mid-body. Trace: n 2, 4, 8, 16; total 2, 6, 14, 30.
2. "In `count.py`, how many times does the body run?" → **5**; 6 means they counted the failed test.
3. "Why `while` for digit sum, not `for`?" → **we do not know in advance how many digits**.

::: misconception
"The condition is always watching." It is a gate at the top of the loop: Python looks only when it comes back to the gate. The rest of the body still runs after the variable changes.
:::

**Check before moving on.** "Trace `digit_sum.py` for 306." (digits 6, 0, 3; total 9)

**Assign.**

- **Easy:** Practice Q1; the "Your turn" reverse of 472 (`rev = 274`).
- **Core:** Practice Q12: digit sum with a trace table for 506. *Rubric (5): `num > 0` (1), `% 10`, `// 10`, `+=` (2), trace table (1), answer 11 (1).*
- **Stretch:** Practice Q11: `while` vs `for`, with an example of each.

**Use.** Notes 4.2, Figure 4.5, trace tables · Interactive: Loop tracer · Exam: Q1, Q11, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2b Sentinels, validation, infinite loops

*25 min · Sessions 3–4 (lab) · Medium*

::: keyidea
A sentinel is a "stop" value, such as 0; a sentinel loop reads until it arrives. A loop whose condition never becomes `False` is infinite: stop it with **Ctrl+C**.
:::

**Open with.** A canteen cashier adds the day's sales but does not know how many there will be. Show `sales.py`: why two `input()` lines?

**Board example.** `sales.py` with 180, 250, 90, 0 → `Total sales: Rs 520`. The first `input()` gives the condition a value; the second, last in the body, means each value is tested before it is added. Then students run `valid_marks.py` with 120, -5, 85. Finally everyone runs `forever.py`, stops it with Ctrl+C (`KeyboardInterrupt`), and adds `count += 1`.

**Ask the class.**

1. "Why is a sentinel loop written with `while`, not `for`?" → **we do not know the count in advance; `for` over a range needs it before it starts**.
2. "In `digit_sum.py`, you forget `num = num // 10`. What happens?" → **infinite loop: `num > 0` stays True; press Ctrl+C**.
3. "Is the sentinel 0 ever added?" → **no**. "Yes" means they have not traced the two `input()` lines.

::: misconception
Students put `total += sale` after the second `input()`, so the 0 is added and the first sale is lost. Ask them to trace `sales.py` with 180, 0.
:::

**Check before moving on.** "How do you stop a program stuck in a loop?" (Ctrl+C; or Shell → Restart Shell in IDLE)

**Assign.**

- **Easy:** 4.2 "Check yourself" items 2 and 3, in writing.
- **Core:** Practice Q13: count and average until 0, and why 0 is a sentinel. *Rubric (5): sentinel explained (1), input before loop and at end of body (1), count and total with `+=` (1), average only if count is not 0 (1), sample run (1).*
- **Stretch:** Make `valid_marks.py` also count how many invalid tries were made.

**Use.** Notes 4.2 (Sentinel loops, Input validation, Infinite loops) · Exam: Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2c for and range()

*35 min · Session 4 (lab) · Easy*

::: keyidea
A `for` loop takes the items of a sequence one at a time. `range(start, stop, step)` **never includes `stop`**; a negative step counts down.
:::

**Open with.** Read `range(1, 11)` aloud as "from 1, *stop before* 11". Never say "up to".

**Board example.** Figure 4.6. Students type each line at `>>>` and say the answer to a neighbour first: `list(range(5))` → `[0, 1, 2, 3, 4]`; `range(2, 11, 2)` → 2 to 10; `range(10, 0, -3)` → `[10, 7, 4, 1]`; `range(5, 1)` → `[]`; step 0 → `ValueError`. Then run `table.py` for 7; change it to stop at 5, then to count down from 10.

**Ask the class.**

1. ConcepTest 3: `for i in range(10, 2, -2): print(i, end=" ")` → **`10 8 6 4`**. Students test it before the re-vote. `... 2` means they include `stop`; "nothing" means they think `start` must be smaller.
2. "Values of `range(3, 15, 4)`? How many iterations?" → **3, 7, 11; 3 times**. 15 means off by one.
3. "Which `range()` gives exactly 1 to `n`?" → **`range(1, n + 1)`**.

::: misconception
"`range(1, 10)` gives 1 to 10." The stop value is never included: it gives 1 to 9. Count the items in the notes' range table with the class.
:::

**Check before moving on.** "Write the `range()` call that gives 5, 4, 3, 2, 1." (`range(5, 0, -1)`)

**Assign.**

- **Easy:** Practice Q3 (`range(10, 0, -3)`).
- **Core:** Write five `range()` calls for given lists (odd numbers 1–9; 20 down to 0 in 5s; …), with their counts, then check them at `>>>`. *Rubric: correct call (1 each), correct count (1 each).*
- **Stretch:** Print the tables of 1 to 3 using `table.py`'s loop inside another loop.

**Use.** Notes 4.2 (for loop and range), Figure 4.6, range table · Interactive: Loop tracer · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2d Strings, factorial, Fibonacci, nested loops

*60 min · Session 5 (lab) · Hard*

::: keyidea
For **each** iteration of the outer loop, the inner loop runs **completely**. In patterns, the outer loop chooses the row and the inner loop prints that row's items.
:::

**Open with.** A clock: the minute hand (inner loop) goes all the way round for each step of the hour hand (outer loop).

**Board example.** `vowels.py`: students use their own name or district ("Kathmandu" gives 3). `factorial.py`: why `fact = 1`? Try 0: every answer becomes 0. `fibonacci.py`: `end=" "` keeps one line; `a, b = b, a + b` computes both right sides first. Then `triangle.py` with its trace table (row `i` has `i` stars); the class predicts `patterns.py` before running.

**Ask the class.**

1. "In `triangle.py`, how many times does `print("*", end=" ")` run for 4 rows?" → **10** (1+2+3+4). 4 means they count only the outer loop.
2. "Why does `fact` start at 1?" → **multiplying by 0 makes every answer 0**; and for `n = 0` it correctly prints 1.
3. "What does the `print()` after the inner loop do?" → **starts a new line, once per row**. "Prints a star" means they misread the indentation.

::: misconception
Students run pattern code before they understand it, then change lines at random. Make the class fill the `triangle.py` table (i, inner `range(i)`, stars) before running any pattern.
:::

**Check before moving on.** "Which one line of `triangle.py` changes to make the inverted triangle?" (the outer loop: `for i in range(rows, 0, -1):`)

**Assign.**

- **Easy:** Change `triangle.py` to 5 rows, then to `#`.
- **Core:** Practice Q15: nested loop, star triangle and number triangle, with a trace of `i` and `j`. *Rubric (10): definition (2), program (a) (2), program (b) (2), rows/items explained (2), trace (2).*
- **Stretch:** `pyramid.py`: explain `" " * (rows - i)` and make a 6-row pyramid.

**Use.** Notes 4.2 (strings, factorial and Fibonacci, nested loops, while vs for table) · Interactive: Loop tracer · Exam: Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3a break, continue, loop else

*60 min · Session 6 · Hard*

::: keyidea
`break` ends the whole loop; `continue` skips only the rest of this iteration. A loop's `else` runs only when the loop ends **without** `break`.
:::

**Open with.** You search 60 answer sheets for roll 23: once found, you stop (`break`). You skip absent students' sheets (`continue`).

**Board example.** Figure 4.7. `break_demo.py` beside `continue_demo.py`, "one word different": `1 2 3 | loop over` vs `1 2 3 5 6 7 | loop over`. Compare `shop_bill.py` (`while True` + `break`, one `input()`) with `sales.py`. Then `prime.py`: pairs trace 21 (`d = 3` divides; `break`; `else` skipped) and 13 (no `break`; `else` prints prime). Point at the `else` under `for`.

**Ask the class.**

1. ConcepTest 4: `range(1, 6)`, `continue` at 3, `break` at 5, `print`, then `else: print("done")` → **`1 2 4`**. `done` too means they think `else` always runs; `1 2` means `continue` ends the loop; `5` too means `break` finishes the iteration.
2. "When does a loop's `else` run?" → **only when the loop ends without `break`**.
3. "`break_demo.py` with `n == 6`?" → **`1 2 3 4 5 | loop over`**.

::: misconception
"`continue` ends the loop." It ends only the current iteration. Also, in a `while` loop an update placed after `continue` is skipped, so the loop never ends: show it once and stop it with Ctrl+C. Colour the `for` and its `else` the same, in the same column.
:::

**In-class activity (13 min, Parsons puzzle).** "PIN machine": pairs arrange 9 unindented lines (3 tries, `break` on the right PIN, `else` prints `Card blocked.`); `continue` is the extra line. For 1111, 2222, 3333: `Wrong PIN.` ×3, then `Card blocked.` The usual error puts `else` under `if`.

**Check before moving on.** "Change `continue` to `break` in `for n in range(1, 6): if n % 2 == 0: continue; print(n)`." (`1 3 5` becomes `1`)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** Practice Q16: prime check with for-else, traced for 15 and 7. *Rubric (10): prime defined (1), program (3), `else` explained (2), trace 15 (2), trace 7 (2).*
- **Stretch:** Practice Q17 (momo shop bill).

**Use.** Notes 4.3, Figure 4.7, loop else · Interactive: Loop tracer · Exam: Q2, Q16, Q17.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3b pass, assert, return

*60 min · Session 7 (lab) · Medium*

::: keyidea
`pass` fills an empty block and does nothing. `assert` stops the program when a must-be-true condition is false. `return` ends a function and gives back a value.
:::

**Open with.** In plain words: `pass` = "nothing here yet", `assert` = "this must be true", `return` = "here is my answer".

**Board example.** Students run `plan.py`, delete `pass`, and read the `IndentationError`. Then `pass_vs_continue.py`: predict, run (`a b c` vs `a c`). `assert 0 <= marks <= 100, "..."` at `>>>` with 85 (silent) and 105 (`AssertionError`). Then `square.py` (16, 82) and `is_prime.py` (prints from 2 because `n < 2` returns `False`).

**Ask the class.**

1. "`pass` or `continue`: which skips the `print` for `b`?" → **`continue`**. "`pass`" means they think `pass` jumps.
2. "Why not check user input with `assert`?" → **`python -O` removes asserts, and a failed assert crashes instead of asking again**. Use `if` or a `while` loop.
3. "Can you use `return` to stop a loop at top level?" → **No: `SyntaxError: 'return' outside function`**. Use `break` in a loop.

::: misconception
"`assert` is a function": `assert(x > 0, "msg")`. Python sees one non-empty tuple, always true, so it never fails. Let them type it and read `SyntaxWarning: assertion is always true`. Write it without brackets.
:::

**Check before moving on.** "Give one place to use `pass` and one to use `assert`." (an empty block planned for later; checking your own calculation, as in `percent.py`)

**Assign.**

- **Easy:** Practice Q4, Q5; "Your turn" non-multiples of 3 (`1 2 4 5 7 8 10 11 13 14`).
- **Core:** "Number explorer" menu (1 week): table, prime, digit sum, triangle, 0 to exit; trace table for your roll number. *Rubric (10): menu repeats and exits (2), invalid choice (1), options correct incl. prime for 0, 1, 2 (4), trace (2), explanation (1).*
- **Stretch:** Practice Q14: all five statements with an example each.

**Use.** Notes 4.3 (pass, assert, return), statements table · Exam: Q4, Q5, Q14.
