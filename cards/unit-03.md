# Unit 3: Operators — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 3.1 Arithmetic operators | 60 min | Medium | `//` and `%` with negative numbers | Seconds to hours, minutes, seconds |
| 3.2 Precedence and associativity | 30 min | Medium | "BODMAS": doing `/` before `*`; `-2 ** 2` | Evaluate three expressions step by step |
| 3.3 Bitwise operators | 40 min | Hard | `~12` giving `-13`; `^` read as power | Bitwise working for two numbers |
| 3.4a Compound assignment | 10 min | Easy | `x =+ 5` instead of `x += 5` | Trace a savings program |
| 3.4b Relational operators | 15 min | Easy | `=` vs `==`; `"10" < "9"` is `True` | Predict comparison results |
| 3.4c Boolean operators and short-circuit | 25 min | Hard | `and`/`or` return an operand, not a `bool` | Momo shop calculator |

**Needs from before:** Unit 2 types (`int`, `float`, `str`, `bool`), `input()` returns a `str`, `int()`; Unit 1 interactive and script mode. **Sets up:** Unit 4 (Control Statements): every `if` and `while` condition, and `+=` counters in loops.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.1 Arithmetic operators

*60 min · Session 1 · Medium*

::: keyidea
`/` always gives a float; `//` divides and rounds **down**; `%` gives the remainder. `(a // b) * b + a % b` always equals `a`.
:::

**Open with.** "A bus from Kathmandu to Pokhara takes 415 minutes. How many hours and minutes?" Then run live: `10 / 2`, `7.5 // 2`, `2 ** -1` (`5.0`, `3.0`, `0.5`). Write the plain meanings: *floor = go down to a whole number*, *remainder = what is left over*.

**Board example.** `journey.py`: `hours = minutes // 60`, `left = minutes % 60`. For 415: `6 hours 55 minutes`; check $6 \times 60 + 55 = 415$. Then a number line: `-7 / 2` is `-3.5`; go *left* to `-4`. So `-7 // 2` is `-4` and `-7 % 2` is `1`: $(-4) \times 2 + 1 = -7$. Show `int(-3.5)` (`-3`) beside it.

**Ask the class.**

1. "`print(-11 // 3, -11 % 3)`?" → **`-4 1`**. `-3 -2` means "cut off the decimal" (truncation); `-4 -1` gives `%` the sign of `-11`, not of the divisor.
2. "`"5" * 3`?" → **`'555'`**. `15` means they forget `"5"` is text.
3. "Type of `7.5 // 2`?" → **`float` (`3.0`)**. `int` means they missed "any float operand gives a float".

::: misconception
"`//` cuts off the decimal." True only for positive numbers. Teach one method, not a sign rule: find `a // b` by going left on the number line, then `a % b = a - (a // b) * b`. Use the sign rule ("same sign as the divisor") only as a check.
:::

**In-class activity (10 min, pairs).** *Number line pairs:* fill `//` and `%` by hand for `19, 4` · `-19, 4` · `19, -4` · `-19, -4`, then check in Python (`4, 3`; `-5, 1`; `-5, -1`; `4, -3`). Ask: "What do you notice about the sign of `%`?"

**Check before moving on.** "`print(-9 // 2, -9 % 2)`?" (`-5 1`)

**Assign.**

- **Easy:** Practice Q1, Q2, Q4 (write the check line under Q4).
- **Core:** Practice Q11 (fewest Rs 100, Rs 10 and Rs 1 for 1234). *Rubric (5): `int()` on input (1), `// 100` (1), `% 100 // 10` (1), `% 10` (1), correct output (1).*
- **Stretch:** Practice Q8, with a check line for one negative `//` example.

**Use.** Notes 3.1, Figure 3.2 · Exam: Q1, Q2, Q4, Q8, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2 Precedence and associativity

*30 min · Session 2 · Medium*

::: keyidea
Higher precedence goes first. On a tie, Python goes **left to right**, except `**`, which goes **right to left**.
:::

**Open with.** "What is `2 + 3 * 4`?" Add first: 20. Multiply first: 14. Python follows fixed rules and says 14. Precedence is "which kind goes first"; associativity is "which side goes first on a tie".

**Board example.** The precedence table, levels 1-5 only today: brackets, `**`, unary, `* / // %`, `+ -`. Run `8 / 2 * 4` (`16.0`), `2 ** 3 ** 2` (`512`), `-2 ** 2` (`-4`). Then evaluate `2 + 3 * 4 ** 2 // 5 - 1` with Figure 3.3: `16` → `48` → `9` → `11` → `10`. Finish with Bina's marks: `78 + 85 + 92 / 3` is `193.66...`; `(78 + 85 + 92) / 3` is `85.0`.

**Ask the class.**

1. "`print(-2 ** 2 + 8 / 2 * 2)`?" → **`4.0`**. `12.0` reads `-2 ** 2` as `(-2) ** 2`; `-2.0` is BODMAS (`2 * 2` first); `4` forgets `/` gives a float.
2. "`100 / 10 * 2`?" → **`20.0`**. `5.0` means they did `*` first.
3. "Why is `-3 ** 2` equal to `-9`?" → **`**` beats the unary minus on its left**. Write `(-3) ** 2` for `9`.

::: misconception
"BODMAS: division before multiplication, so `8 / 2 * 4` is `1.0`." `*` and `/` share one level; ties go left to right, giving `16.0`. Tell students: when in doubt, add brackets.
:::

**Check before moving on.** "Evaluate `20 - 2 ** 3 // 3` step by step." (`8`; `8 // 3` = `2`; `20 - 2` = `18`)

**Assign.**

- **Easy:** Practice Q5; the 3.2 "Your turn" (`20 - 6 // 4 * 3 + 2 ** 3 ** 0`, answer `19`).
- **Core:** Practice Q9 (`5 + 2 * 3 ** 2 // 4 % 5 - 1`, answer `8`). *Rubric (5): precedence defined (1), associativity defined (1), `3 ** 2` first (1), level 4 left to right (1), final `8` (1).*
- **Stretch:** Practice Q13(a) and Q14(c): find the result and fix the brackets.

**Use.** Notes 3.2, Figure 3.3, precedence table · Interactive: Operator order, step by step · Exam: Q5, Q9, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3 Bitwise operators

*40 min · Sessions 2–3 · Hard*

::: keyidea
Bitwise operators work column by column on the binary form of integers. `x << n` is `x * 2 ** n`, `x >> n` is `x // 2 ** n`, and `~x` is `-(x + 1)`.
:::

**Open with.** A college lab has four lights. One number stores them all, one bit per light. `state = 0b1010`: OR with `0b0001` turns A on, AND with `0b0100` tests C, XOR with `0b0010` flips B.

**Board example.** `12` = `1100`, `10` = `1010`, column by column: `&` = `1000` = 8, `|` = `1110` = 14, `^` = `0110` = 6. Shifts: `12 << 2` = 48, `12 >> 2` = 3. Stop here in Session 2. Session 3, `~`: 8 boxes `-128, 64, 32, 16, 8, 4, 2, 1`; `12` = `00001100` flips to `11110011` = $-128 + 64 + 32 + 16 + 2 + 1 = -13$.

**Ask the class.**

1. "What is `~7`?" → **`-8`**. `-7`: `~` is just a minus; `0`: flipped only `111` and forgot the 0s on the left.
2. "`2 ^ 3`?" → **`1`** (XOR). `8` means they read `^` as power.
3. "Why is `5 << 3` equal to 40?" → **each left move doubles: $5 \times 2^3$**.

::: misconception
"Python stores negatives in two's complement." Say "acts as if": Python stores a sign and a size, which is why `bin(-13)` is `'-0b1101'`. Use the 8-bit picture to *explain* `~`, and `-(x + 1)` to *calculate*. Proof that convinces: `x + ~x` is all 1s, which is `-1`.
:::

**Check before moving on.** "`~30`, and your rule?" (`-31`; `~x = -(x + 1)`) "`10 & 6`?" (`1010 & 0110` = `0010` = 2)

**Assign.**

- **Easy:** Practice Q6; the 3.3 "Your turn" (`a = 9`, `b = 5`).
- **Core:** Practice Q10 (`a = 6`, `b = 3`). *Rubric (5): binary forms (1), `&` and `|` (1), `^` (1), `~6` = `-7` (1), both shifts (1).*
- **Stretch:** Practice Q13(c) (`7 & 3 | 8 ^ 2`, answer `11`) and Q14(d).

**Use.** Notes 3.3 · Interactive: Bitwise operators on bits · Exam: Q6, Q10, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4a Compound assignment

*10 min · Session 3 · Easy*

::: keyidea
A compound assignment operator does an operation and an assignment in one step: `x += 5` means `x = x + 5`.
:::

**Open with.** The shop bill grows as items are added: `total = total + 180`. Programmers write this so often that Python has a short form, `total += 180`. Read it aloud as "increase by".

**Board example.** Trace `savings.py` on the board, one line at a time:

- `balance = 500`
- `+= 200` → 700
- `-= 150` → 550
- `*= 2` → 1100
- `//= 3` → 366

Output: `Balance: 366`. Show the table: every binary arithmetic and bitwise operator has a compound form (`-=`, `*=`, `/=`, `//=`, `%=`, `**=`, `&=`, `|=`, `^=`, `<<=`, `>>=`). Unary `~` has none.

**Ask the class.**

1. "`count` is 4. After `count =+ 1`, what is `count`?" → **`1`**. Python reads it as `count = +1`. If they say `5`, they cannot see the order of the symbols.
2. "Can we write `count++`?" → **No**. Python has no `++`; write `count += 1`.
3. "`x += 3` when `x` was never given a value?" → **NameError**. The variable must already exist.

::: misconception
"`x =+ 5` adds 5." It stores 5, loses the old value and gives no error message. Read the symbols aloud: `=+` is "becomes plus five"; `+=` is "increase by". The `+` comes first.
:::

**Check before moving on.** "Rewrite `marks = marks * 2` with a compound operator." (`marks *= 2`)

**Assign.**

- **Easy:** Rewrite five assignments in the short form: `a = a - 4`, `b = b * 3`, `c = c // 2`, `d = d ** 2`, `e = e << 1`.
- **Core:** Practice Q14(b): explain what `count =+ 1` does and correct it. *Rubric (2): reads it as `= +1`, `count` becomes 1 (1); fix `count += 1` gives 5 (1).*
- **Stretch:** Write your own one-week savings trace with four compound operators. Predict the final balance, then run it.

**Use.** Notes 3.4, compound assignment table · Exam: Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4b Relational operators

*15 min · Session 3 · Easy*

::: keyidea
A relational operator compares two values and gives `True` or `False`. `=` **stores** a value; `==` **asks** whether two values are equal.
:::

**Open with.** "Free delivery if the bill is at least Rs 1000." The program must ask a yes/no question: `bill >= 1000`. Read aloud: `=` is "becomes", `==` is "is equal to?".

**Board example.** The six operators: `5 == 5.0` (`True`), `5 != 3` (`True`), `3 < 2` (`False`), `40 >= 45` (`False`). Chain: `marks = 72`, `60 <= marks < 80` → `True`. Strings by code point: `ord("Z"), ord("a")` → `(90, 97)`, so `"Zebra" < "apple"` is `True`; `"ram" < "ramesh"` is `True`; `"10" < "9"` is `True`. Mention once: `0.1 + 0.2 == 0.3` is `False`. Do not explain float storage.

**Ask the class.**

1. "Why is `"10" < "9"` `True` but `10 < 9` `False`?" → **strings compare character by character: `"1"` (49) is before `"9"` (57)**. A wrong answer means they forget `input()` gives text; convert with `int()` first.
2. "`"5" == 5`?" → **`False`**: text never equals a number. And `"5" < 5`? → **TypeError**.
3. "`x == 10` when `x` is 3: what is `x` afterwards?" → **still 3**. `==` never changes `x`.

::: misconception
"`=` and `==` are the same." Write `x = 5` and `x == 5` side by side; run both in interactive mode. The first shows nothing and changes `x`; the second shows `True` or `False` and changes nothing.
:::

**Check before moving on.** "`3 < x <= 7` with `x = 7`?" (`True`: `3 < 7` and `7 <= 7`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Predict, then check in Python: `5 == 5.0`, `"apple" < "banana"`, `"Ram" < "ram"`, `"100" < "25"`, `18 <= 18 < 60`. *Rubric (5): one mark each, with a one-line reason.*
- **Stretch:** Practice Q12, the relational, chained and string parts only.

**Use.** Notes 3.4, relational operators table · Exam: Q3, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4c Boolean operators and short-circuit

*25 min · Session 3 · Hard*

::: keyidea
`and`, `or`, `not` combine true/false values. `and` and `or` **stop as soon as the answer is known** and return one of the operands, not always `True` or `False`.
:::

**Open with.** "Free delivery if the bill is at least Rs 1000 **or** the customer is a member." Act out Figure 3.4: one student is `A`, one is `B`. For `and`, if `A` says "falsy", `B` never speaks.

**Board example.** Truth table for `and`, `or`, `not`. Falsy: `False`, `0`, `0.0`, `""`, `None`; `bool(" ")` and `bool("0")` are `True`. Run: `0 and 5` → `0`; `3 and 5` → `5`; `"" or "Guest"` → `'Guest'`; with `n = 0`, `n != 0 and 100 / n > 5` → `False`, no ZeroDivisionError.

**Ask the class.**

1. "`print(3 and 0 or "Guest")`?" → **`Guest`**. `True`/`False`: they think `and`/`or` always give a `bool`. `0`: stopped after `and`, or did `or` first.
2. "Is `"0"` truthy?" → **Yes**, it is not empty. "No" means they look at the digit, not the emptiness.
3. "Anil: GPA 3.8, income 620000, national player. `gpa >= 3.6 and income < 500000 or player`?" → **`True`**: `and` first gives `False`, then `False or True`.

::: misconception
"`and` and `or` always give `True` or `False`." Run `"" or "Guest"` and let students see `'Guest'`. Then ask them to say what `A` returns at each step of Figure 3.4.
:::

**In-class activity (7 min, pairs).** Practice Q14, the four momo-shop bugs: one bug per pair, then share. Point to the marking points in "Answers".

**Check before moving on.** "`n = 0`. Why does `n != 0 and 50 / n > 2` give no error?" (the left side is False, so `and` never runs the division)

**Assign.**

- **Easy:** Practice Q7; the 3.4 "Your turn" (`x = 7`, `y = 0`, `name = ""`).
- **Core:** *Momo shop calculator* (`momo.py`, 1 week, no `if`): plates of 10 and leftovers, bill at Rs 180 a plate with `+=` for a Rs 50 packing charge, free delivery if "bill at least 1000 or member", and a precedence explanation. *Rubric (10): `int()` (1), `//` and `%` (2), bill with `+=` (2), `>=` and `or` correct in both runs (3), precedence explanation (2).*
- **Stretch:** Practice Q12 and Q13(b).

**Use.** Notes 3.4, Figure 3.4, truth table · Exam: Q7, Q12, Q13, Q14.
