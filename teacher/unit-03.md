# Unit 3: Operators — Teacher Guide

## At a glance
**Hours:** 3 (three 60-minute sessions). All three can run in a classroom with one projector running Python, but students learn this unit best if they can test expressions themselves; use the lab for Session 1 or 3 if you can.

**Learning objectives**
1. Use `+ - * / // % **`, including `//` and `%` with negative numbers.
2. Evaluate an expression step by step using precedence and associativity.
3. Work out `&`, `|`, `^`, `~`, `<<`, `>>` in binary.
4. Rewrite assignments with `+=` and the other compound operators.
5. Write conditions with relational and Boolean operators; explain short-circuit evaluation.
6. Find and fix operator mistakes in a short program (Practice Q14).

**Hardest ideas**
- **Negative `//` and `%`.** Students expect `-7 // 2` to be `-3` ("cut off the decimal"). Floor means *go down*, and `%` takes the sign of the divisor.
- **`~` and two's complement.** `~12` giving `-13` looks like magic. The notes say Python only acts *as if* it used two's complement; it really stores a sign and a size (3.3, "Bitwise NOT").
- **`and`/`or` return an operand, not always `True`/`False`** (3.4, "Short-circuit evaluation", Figure 3.4).

Language tip: write the operator names on the board with a plain meaning: *floor = go down to a whole number*, *remainder = what is left over*, *operand = the thing the operator works on*, *falsy = counts as False*.

## Session plan

### Session 1 (60 min): Arithmetic operators (3.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" (types, `input()`, `print()` in scripts) | Before you start |
| 5-17 | Mini-lecture: operator, operand, unary/binary; the seven-operator table; the three type rules with Figure 3.2. Live: `10 / 2`, `7.5 // 2`, `2 ** -1` | 3.1, Figure 3.2 |
| 17-25 | Worked example "Hours and minutes for a bus journey" (415 minutes); then the 3725-seconds "Your turn" in pairs | 3.1 |
| 25-35 | Mini-lecture: the rule `a = (a // b) * b + a % b`; then "Negative numbers: floor means go down" with the number line (see Sticking points) | 3.1 |
| 35-45 | In-class activity: "Number line pairs" (see below) | 3.1 |
| 45-52 | ConcepTest 1: vote, pair discussion, re-vote | 3.1 misconception |
| 52-55 | Strings: `"Ram" + "Hari"`, `"5" * 3`; link to 3.1 "Check yourself" Q3 (`9090`) | 3.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Precedence, and bitwise operators without `~` (3.2, 3.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.1 "Check yourself" Q1-Q3 | 3.1 |
| 5-17 | Mini-lecture: precedence vs associativity; the precedence table (focus on levels 1-5 today); `8 / 2 * 4`, `2 ** 3 ** 2`, `-2 ** 2` | 3.2 |
| 17-25 | Worked example "Evaluating an expression step by step" on the board with Figure 3.3 (or on the interactive page "Operator order, step by step"); then "Average marks: why brackets matter" | 3.2, Figure 3.3 |
| 25-32 | ConcepTest 2; then the 3.2 "Your turn" (answer 19) in pairs | 3.2 |
| 32-45 | Mini-lecture: bits, binary place values, `bin()`, `0b`; the `12` and `10` column working for `&`, `\|`, `^`; shifts as `* 2 ** n` and `// 2 ** n` | 3.3 |
| 45-55 | Worked example "Switching lab lights with bits"; students do the 3.3 "Your turn" (`a = 9`, `b = 5`) for `&`, `\|`, `^`, `<<`, `>>` only | 3.3 |
| 55-60 | Exit ticket, Session 2 | |

Stop 3.3 before "Bitwise NOT". Students are tired by minute 45; `~` needs a fresh start.

### Session 3 (60 min): `~`, then assignment, relational and Boolean operators (3.3 end, 3.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.3 "Check yourself" Q1 and Q3 | 3.3 |
| 5-15 | Mini-lecture: "Bitwise NOT: `~x = -(x + 1)`" with the 8-bit working of `~12` (see Sticking points); show the flip on the interactive page "Bitwise operators on bits" | 3.3 |
| 15-20 | ConcepTest 3; finish the `~a` part of the 3.3 "Your turn" | 3.3 |
| 20-28 | Compound assignment table; trace `savings.py` on the board (500 → 366); the `x =+ 5` misconception | 3.4 |
| 28-38 | Relational operators, `=` vs `==`, chained comparisons, string comparison with `ord()` (`"10" < "9"`) | 3.4 |
| 38-48 | Boolean operators, truthiness, short-circuit with Figure 3.4; ConcepTest 4 | 3.4, Figure 3.4 |
| 48-55 | Pairs: Practice Q14 (the four momo-shop bugs), one bug per pair, then share. Point to its marking points in "Answers" | Practice questions |
| 55-60 | Exit ticket, Session 3 | |

If time is short, set the "Scholarship rule at a college" worked example and the 3.4 "Your turn" as homework. Do not cut `~` or short-circuit.

## ConcepTests
All answers checked on Python 3.12.

**ConcepTest 1.** What does `print(-11 // 3, -11 % 3)` show?
A. `-3 -2`  B. `-4 1`  C. `-4 -1`  D. `-3 2`
**Answer: B.** `-11 / 3` is about `-3.67`; floor goes *down* to `-4`; check $(-4) \times 3 + 1 = -11$. A: "cut off the decimal" (truncation, as in C); this is the 3.1 misconception. C: floors correctly but gives the remainder the sign of `-11`; in Python it follows the divisor `3`. D: truncates, then copies the positive remainder of `11 % 3`.

**ConcepTest 2.** What does `print(-2 ** 2 + 8 / 2 * 2)` show?
A. `4.0`  B. `12.0`  C. `-2.0`  D. `4`
**Answer: A.** `-(2 ** 2)` = `-4`; `8 / 2 * 2` = `8.0` (left to right); `-4 + 8.0` = `4.0`. B: reads `-2 ** 2` as `(-2) ** 2`. C: "BODMAS" order, doing `2 * 2` first (the 3.2 misconception). D: forgets that `/` always gives a float.

**ConcepTest 3.** What is `~7`?
A. `-8`  B. `-7`  C. `0`  D. `8`
**Answer: A** (`-(7 + 1)`). B: thinks `~` is just a minus sign. C: flips only the three visible bits (`111` → `000`) and forgets the 0s on the left, which also flip to 1s. D: knows "+1" but loses the sign.

**ConcepTest 4.** What does `print(3 and 0 or "Guest")` show?
A. `True`  B. `False`  C. `Guest`  D. `0`
**Answer: C.** `and` first: `3` is truthy, so `3 and 0` returns `0`; then `0` is falsy, so `0 or "Guest"` returns `"Guest"`. A and B: think `and`/`or` always give a `bool`. D: stops after `and`, or does `or` first.

Aim for 30-70% correct on the first vote. If more than 70% are right, skip the pair discussion and explain the most common wrong option in one line.

## In-class activity
**"Number line pairs"** (10 min, Session 1, pairs)
Draw a number line from `-6` to `6` on the board. Each pair copies this table and fills it **by hand first**, using the rule "floor = go left on the number line" and then `remainder = a - (a // b) * b`:

| Expression | Exact `a / b` | `a // b` | `a % b` |
|---|---|---|---|
| `19, 4` | 4.75 | | |
| `-19, 4` | -4.75 | | |
| `19, -4` | -4.75 | | |
| `-19, -4` | 4.75 | | |

Then they check every cell in Python (or you run it on the projector).

**Expected output:** `4, 3`; `-5, 1`; `-5, -1`; `4, -3`. Ask two pairs: "What do you notice about the sign of `%`?" Target answer: it always has the sign of the divisor (or is 0), as in 3.1. This prepares students for Practice Q4 and 3.1 "Check yourself" Q2.

## Exit ticket
**Session 1**
1. Write the output of `print(-9 // 2, -9 % 2)`. *(`-5 1`)*
2. Why is `"4" * 2` not `8`? *(`"4"` is text; `*` repeats it: `'44'`)*

**Session 2**
1. Evaluate `20 - 2 ** 3 // 3` step by step. *(`2 ** 3` = 8; `8 // 3` = 2; `20 - 2` = 18)*
2. Find `10 & 6` with the binary columns. *(`1010 & 0110` = `0010` = 2)*

**Session 3**
1. Write the value of `~30` and the rule you used. *(`-31`; `~x = -(x + 1)`)*
2. `n = 0`. Why does `n != 0 and 50 / n > 2` give no error? *(the left side is False, so `and` never runs the division)*

## Common sticking points
- **Negative floor division.** Do not say "drop the decimal". Say "go *left* on the number line to the first whole number". `-3.5` is between `-4` and `-3`; left is `-4`. Show `int(-3.5)` (gives `-3`) next to `-7 // 2` (gives `-4`), so students see that `int()` cuts towards zero and `//` goes down.
- **Negative modulo.** Never teach a separate sign rule first. Teach one method: find `a // b` first, then `a % b = a - (a // b) * b`. For `-7 % 2`: `-7 - (-4) * 2 = -7 + 8 = 1`. The sign rule ("same sign as the divisor") is a check afterwards. A clock helps: one hour before midnight is `-1 % 24`, which is `23`, not `-1`.
- **Exam habit for `//` and `%`.** Ask students to write the check line from the notes, such as $(-4) \times 2 + 1 = -7$, under every answer. Q4 and Q8 give marks for justification.
- **`~` and two's complement: say "acts as if".** Python does not store negative numbers as two's complement bits; it stores a sign and a size. Its bitwise operators *behave as if* every number had two's complement bits, with as many bits as needed. Students need the 8-bit picture only to *explain* `~` (as in the Q10 model answer), and the rule `~x = -(x + 1)` to *calculate*.
- **Teaching `~` (Session 3, 5-15).** (1) Write 8 boxes and label them `-128, 64, 32, 16, 8, 4, 2, 1`; stress that only the leftmost one is negative. (2) Write `12` = `00001100`, flip every bit: `11110011`. (3) Add the labels: $-128 + 64 + 32 + 16 + 2 + 1 = -13$. (4) Why always `-(x + 1)`? Add `x` and `~x` column by column: every column is 1, so the sum is `11111111` = $-128 + 127 = -1$. Then `x + ~x = -1`, so `~x = -1 - x`. This short proof convinces more students than any rule.
- **Showing the bits in Python.** `bin(-13)` gives `'-0b1101'`, a minus sign and the size, not two's complement (3.3). If students ask "where are the 1s?", show `bin(~12 & 0b11111111)`, which gives `'0b11110011'`: AND with eight 1s keeps the last 8 bits. Use it as a demo only; it is not in the notes or the exam.
- **"Where do the extra 1s come from?"** Explain: a positive number has endless 0s on its left; `~` flips them to endless 1s, and endless 1s on the left mean "negative". That is why `~7` is not `0` (ConcepTest 3).
- **`^` is not power.** Calculators use `^`; Python uses `**`. Q14(d) tests this. Write `2 ^ 3 = 1` and `2 ** 3 = 8` side by side on the board.
- **`=` vs `==` and `=+` vs `+=`.** Read them aloud: `=` is "becomes", `==` is "is equal to?", `+=` is "increase by".
- **`0.1 + 0.2 == 0.3` is `False` (3.4).** Mention it once; do not explain floating-point storage in this course.
- **`and`/`or` return an operand.** Act out Figure 3.4: one student is `A`, one is `B`. For `and`, if `A` says "falsy", `B` never speaks.

## Assignment idea
**"Momo shop calculator"** (take-home, 1 week; no `if` yet, which comes in Unit 4)
Write `momo.py` that:
1. Reads the number of momos made (whole number) and prints how many full plates of 10 there are and how many momos are left over.
2. Reads the number of plates sold, and computes the bill at Rs 180 a plate, using `+=` to add a Rs 50 packing charge.
3. Reads `y` or `n` for membership (`member = input("Member? ") == "y"`) and prints `Free delivery: True/False` using the rule "bill at least 1000 or member".
4. In 3-4 sentences, explain one line of your program where precedence matters.

Paste the outputs for two test runs (one member, one not).

**Rubric (10 marks):** inputs converted with `int()` (1); plates with `//` and leftovers with `%`, correct (2); bill correct with `+=` (2); condition uses `>=` and `or`, gives `True`/`False` correctly in both runs (3); explanation of precedence correct (2).
