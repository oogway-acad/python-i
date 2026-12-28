# Unit 2: Data Types, Input/Output — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 2.1 Character set | 25 min | Easy | thinking Nepali text breaks Python | Classify the characters of a line |
| 2.2 Core data types | 35 min | Medium | `25` vs `"25"`; why `0.1 + 0.2` is not `0.3` | Choose types for a real record |
| 2.3 Tokens | 35 min | Medium | "`print` is a keyword" | Split statements into tokens |
| 2.4 Variables | 25 min | Medium | reading `=` as "equals" | Trace a balance with one variable |
| 2.5 Assignment and swapping | 15 min | Easy | the wrong swap `a = b`, `b = a` | Rotate three seats in one line |
| 2.6 input() and conversion | 45 min | Hard | "I typed a number, so it is a number" | Room area program |
| 2.7 print() and f-strings | 60 min | Medium | packing `{total:.2f}` into one f-string | Marks result program (Q10) |
| 2.8 eval() and safety | 60 min | Hard | "eval accepts more, so it is better" | Review the junior's billing script (Q15) |

**Needs from before:** Unit 1: `>>>` and script mode, `print()`, `type()`, dynamic typing, SyntaxError. **Sets up:** Unit 3 (Operators: `//`, `**`, comparisons, `-=`); Units 5–6 (collections); Unit 7 (`try`/`except`).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1 Character set

*25 min · Session 1 · Easy*

::: keyidea
Python's character set is Unicode: letters, digits, special symbols and whitespace from any language. Python is **case-sensitive**: capital and small letters are different.
:::

**Open with.** The momo bill from Unit 1 had 3 plates fixed in the code. Every customer orders differently: a real program must ask, store, calculate and show (Figure 2.1). Then ask: "Can you use `$`, `@` or even `क` in Python?"

**Board example.** Run live: `ord("A")` → `65`, `ord("a")` → `97`, `ord("क")` → `2325`, `chr(2325)` → `'क'`, `print("नमस्ते, Python!")`. Then draw Figure 2.2 and sort `price_2 = 180  # momo`: letters `price`, `momo`; digits `2`, `180`; symbols `_`, `=`, `#`; whitespace, including the invisible newline.

**Ask the class.**

1. "`ord("B")` is 66. What is `ord("C")`?" → **67**. Letters A to Z have consecutive numbers. A random guess means they missed that every character is a number.
2. "Are `Total` and `total` the same name?" → **no**: `T` (84) and `t` (116) are different characters. "Yes" means they read code like English.
3. "Which group does the newline belong to, and what does it do?" → **whitespace; it ends a statement**. If they say "none", they think invisible means absent.

::: misconception
"Nepali text will break my program." Show `print("नमस्ते")` working. The real limit is the other way: `$` and `?` have no meaning in Python and give a SyntaxError outside strings and comments.
:::

**Check before moving on.** "Is `$` allowed in a variable name?" (No; it belongs in strings and comments only, topic 2.3.)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Take `discount_1 = 50  # festival offer`. List every character under its group (letters, digits, symbols, whitespace). *Rubric: letters (1), digits (1), symbols with their job (2), newline named (1).*
- **Stretch:** Use `ord()` on your own name in English and in Nepali. Explain why `ord("a") - ord("A")` is the same gap for every letter you try.

**Use.** Notes 2.1, Figures 2.1–2.2 · Exam: Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.2 Core data types

*35 min · Session 1 · Medium*

::: keyidea
Every value is an object with a **type**: `int`, `float`, `complex`, `bool`, `str` or `None`. `type()` tells you which. Choose a type by what you will **do** with the value.
:::

**Open with.** A canteen order: 3 plates, Rs 180.50, "Hari", paid or not. You can multiply a number, but not a name. How does Python know?

**Board example.** Run with `type()` live: `2 ** 100` (huge, still `int`), `0.1 + 0.2` → `0.30000000000000004`, `3 + 4j`, `True + True` → `2`, `"25"` vs `25`, `None`. Draw Figure 2.3. Then `city[0] = "P"` → `TypeError: 'str' object does not support item assignment`, next to `marks[0] = 75` working on a list.

**Ask the class.**

1. "Types of `-40`, `40.0`, `"40"`, `False`, `None`, `2 + 0j`?" → **`int`, `float`, `str`, `bool`, `NoneType`, `complex`**. Missing `"40"` means they judge by looks.
2. "Why is `0.1 + 0.2` not exactly `0.3`?" → **floats are stored in binary; 0.1 cannot be exact**. "A bug in Python" means you need to stress every language does this.
3. "List or string: which is mutable?" → **list**. If they say string, rerun `city[0] = "P"`.

::: misconception
"`25` and `"25"` are the same." Both show 25. Run `25 + 1` (26) beside `"25" + 1` (TypeError). Habit: when unsure, ask `type()`.
:::

**In-class activity (10 min, think-pair-share).** Worked example "Choosing data types for a student record": pairs choose types for name, roll number, phone number, percentage, fees paid and scholarship (not decided) before you reveal (*`str`, `int`, `str`, `float`, `bool`, `None`*). Then the momo-order "Your turn".

**Check before moving on.** "Give the type of `"180"`, `180.0` and `None`." (`str`, `float`, `NoneType`)

**Assign.**

- **Easy:** Practice Q5, and the 2.2 "Your turn" (momo order).
- **Core:** Practice Q8: explain the core types, each with `type()` output. *Rubric (5): type defined, `type()` (1); int/float/complex (2); bool and str (1); None plus collections (1).*
- **Stretch:** Pick a real record (bus ticket, recharge slip). Find two values that look numeric but should be `str`, and say why.

**Use.** Notes 2.2, Figure 2.3, mutable/immutable table · Exam: Q5, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.3 Tokens

*35 min · Session 2 · Medium*

::: keyidea
A **token** is the smallest meaningful unit of code. Five kinds: **keywords, identifiers, literals, operators, delimiters**. An identifier uses letters, digits and `_`, does not start with a digit and is not a keyword.
:::

**Open with.** "Ram ate 3 plates of momo." You read words, a number and a full stop, not single letters. Python cuts code into pieces the same way before it understands it (lexical analysis).

**Board example.** Draw Figure 2.4. Run `import keyword`, `len(keyword.kwlist)` → `35` on Python 3.12. Show three broken names: `2nd_year` (starts with a digit), `my-name` (read as "my minus name"), `class` (keyword). Then split `discount = price * 0.1`: identifier, delimiter `=`, identifier, operator, float literal. Five tokens plus NEWLINE; spaces are not tokens.

**Ask the class.**

1. "Valid identifiers: `_total`, `2go`, `roll_no`, `for`, `first name`, `Price1`?" → **`_total`, `roll_no`, `Price1`**. Accepting `for` means they do not know keywords are reserved.
2. "How many tokens in `print("Momo", plates * 180)`?" → **8**. Counting spaces or splitting `"Momo"` into letters shows they missed "meaningful unit".
3. "Why is `True` both a keyword and a literal?" → **it is reserved, and it is a fixed value written in code**.

::: misconception
"`print` is a keyword." It is not in `keyword.kwlist`; it is a built-in name. Run `print = 5`, then `print("Hi")` and show the error. In IDLE, fix it with *Shell → Restart Shell* (Ctrl+F6).
:::

**Check before moving on.** "Is `total-marks` a valid identifier?" (No: `-` is read as minus.)

**Assign.**

- **Easy:** Practice Q1, Q2, Q3.
- **Core:** Split `area = 12.5 * width` and `print("Fare", seats * 850)` into tokens, name each kind and count them. *Rubric: correct split (2), correct kinds (2), correct counts (1).*
- **Stretch:** Practice Q13: every kind of token, identifier rules and PEP 8 conventions, keyword vs identifier.

**Use.** Notes 2.3, Figure 2.4, keyword table, token summary table · Exam: Q1, Q2, Q3, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4 Variables

*25 min · Session 2 · Medium*

::: keyidea
A **variable** is a name that refers to an object in memory. Assignment creates it or moves its arrow. The **type belongs to the object**, not to the name (dynamic typing).
:::

**Open with.** Unit 1 wrote `plates = 3`. Ask: "What did that line create?" Answer: a name tag tied to a value.

**Board example.** Draw Figure 2.5 as names with arrows to objects. Run `plates = 3`, then `Plates` → `NameError ... Did you mean: 'plates'?`. Show `item = "momo"`, then `item = 180`, with `type()` after each: only the arrow moves. Then "Two names, one value": `a = 10`, `b = a`, `a = 20`; draw the arrows; `b` is still 10.

**Ask the class.**

1. "After `x = 5`, `y = x`, `x = 8`: what are `x` and `y`?" → **8 and 5**. Saying `y` is 8 means they think `y = x` links the names, not the values.
2. "`price` exists. Why does `Price` give an error?" → **NameError; Python is case-sensitive, so `Price` has no value**.
3. "What is dynamic typing?" → **the same name can refer to a `str`, then an `int`; no declaration**.

::: misconception
"`balance = balance - 450` is impossible." In maths, `=` means equals. In Python it means "calculate the right side, then point the name at the result". Read it aloud as "balance becomes balance minus 450". Equality is `==` (Unit 3).
:::

**Check before moving on.** "After `a = 10`, `b = a`, `a = 20`, what is `b`?" (10)

**Assign.**

- **Easy:** 2.4 "Check yourself" 1–3.
- **Core:** Trace `balance.py` (Rs 2000, spend 450, then 380) on paper before running it: the value after each line, with arrows. *Rubric: correct values 1550 and 1170 (2), right side worked out first (2), output matches (1).*
- **Stretch:** Write your own one-variable tracker (mobile data left after three days of use) and predict every output line before running it.

**Use.** Notes 2.4, Figure 2.5, worked example "Tracking a hostel student's balance" · Interactive: Names and values.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.5 Assignment and swapping

*15 min · Session 3 (lab) · Easy*

::: keyidea
Assignment **evaluates the whole right side first**, then binds the names. That is why `a, b = b, a` swaps safely in one line.
:::

**Open with.** Two friends want to swap seats, but neither can sit until the other stands up. Swapping two values has the same problem.

**Board example.** Students type `swap_temp.py` (`temp = a`, `a = b`, `b = temp` → `9 5`). Then at `>>>`: `a, b = b, a` → `(9, 5)`; draw Figure 2.6. Show multiple assignment (`item, plates, price = "momo", 3, 180.5`), chained (`total = discount = tax = 0`) and `a, b = 1, 2, 3` → `ValueError: too many values to unpack`. Run `shelf.py` (tea and coffee prices swapped).

**Ask the class.**

1. "With `a = 5`, `b = 9`, what do `a = b` then `b = a` give?" → **both 9; the 5 is lost**. Expecting a swap means they think both lines happen at once.
2. "What does `x, y, z = 4, 5` do?" → **ValueError: not enough values to unpack**. Three names, two values.
3. "After `p = q = 100`, then `q = 200`, what is `p`?" → **100**. "200" means they think chained names stay linked.

::: misconception
"In `x = y = 0`, Python compares `x` and `y`." There is no comparison: 0 is assigned to both. Show `x = 5` afterwards; `y` stays 0.
:::

**Check before moving on.** "Write one line that swaps `tea` and `coffee`." (`tea, coffee = coffee, tea`)

**Assign.**

- **Easy:** 2.5 "Check yourself" 1–3.
- **Core:** The three-seat "Your turn": rotate `left, middle, right = "Asha", "Bikash", "Chandra"` one seat left in one statement, and give the new values. *Rubric: one correct statement (2), correct new values (2), reason: right side first (1).*
- **Stretch:** Practice Q9: multiple, chained and swapping, and why `a, b = b, a` needs no temporary variable.

**Use.** Notes 2.5, Figure 2.6, assignment forms table · Interactive: Names and values ("A swap that goes wrong") · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.6 input() and conversion

*45 min · Session 3 (lab) · Hard*

::: keyidea
`input()` **always returns a `str`**. Convert on the same line: `int()` for counting, `float()` for measuring or money. Text that is not a valid number gives a **ValueError**.
:::

**Open with.** An SMS: digits in a message are still text until you copy them into the calculator. `input()` is the same.

**Board example.** Students run `age.py` with 19: `<class 'str'>`, then `TypeError: can only concatenate str (not "int") to str`. Read the **last line** first. Draw Figure 2.7. Then at `>>>`: `int("25") + 1`, `int(12.9)` → `12` (cuts, no rounding), `int("twenty")` and `int("12.5")` → ValueError, `int(float("12.5"))` → `12`. Run `momo_bill.py` with 3 and 180.50 (`541.5`), then with `two`.

**Ask the class.**

1. ConcepTest 1: user types `5` for `n = input()`; `print(n * 3)`? → **`555`**. `15` means they think digits make a number; "TypeError" means they expect `*` to fail like `+`.
2. ConcepTest 2: user types `12.5`; which gives the int `12`? → **`int(float(x))`**. `int(x)` mixes up cutting a number with reading text.
3. "Number of students; temperature 23.5 °C: which converter?" → **`int()`; `float()`**.

::: misconception
"I typed a number, so it is a number." In the first lab, make students print `type()` of every `input()` they write. Wall rule: *convert on the same line*: `plates = int(input(...))`.
:::

**In-class activity (12 min, pairs: predict, then run).** Ten lines; pairs write value and type, or the error name, before running: `"7" * 3`, `int("7") * 3`, `"5" + "5"`, `int(" 25 ")`, `int(12.9)`, `int("12.5")`, `int(float("12.5"))`, `float("25")`, `int("2 + 3")`, `eval("2 + 3")`. Most mistakes come on `int(12.9)`, `int("12.5")` and `int("2 + 3")`. Ask: which reads plates? price? why not `eval`?

**Check before moving on.** "Write one line that reads a price such as 180.50." (`price = float(input("Price: "))`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** The `room_area.py` "Your turn": read length and breadth in feet, print the area. *Rubric: `float()` for both (2), correct area (1), sample run 12.5 and 10 → 125.0 (1), error shown for text input (1).*
- **Stretch:** Run `momo_bill.py` with `two`, `3.5` and ` 3 `. Predict each result first and explain it.

**Use.** Notes 2.6, Figure 2.7, worked example "A momo bill for any order" · Exam: Q6, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.7 print() and f-strings

*60 min · Session 4 (lab) · Medium*

::: keyidea
`print()` joins values with `sep` (default space) and ends with `end` (default newline). An **f-string** such as `f"Rs {total:.2f}"` gives the neatest control.
:::

**Open with.** `Total bill: Rs 541.5` looks careless. A real receipt shows `Rs 541.50` and a date like `2026-11-27`.

**Board example.** Students predict `print_demo.py` on paper, then run it (`sep=", "`, `sep="-"`, `end="..."`); draw Figure 2.8. Build f-strings in four steps with `total = 541.5`: `"Rs {total}"` (no `f`: braces print), `f"Rs {total}"`, `f"Rs {total:.2f}"`, `f"Rs {3 * 180}"`. Read `.2f` aloud as "fixed-point, 2 decimals". Then `"Rs {:.2f}".format(541.5)` and the three-ways table.

**Ask the class.**

1. ConcepTest 3: `total = 541.456`; `print("Total:", f"Rs {total:.2f}")`? → **`Total: Rs 541.46`**. `541.45` means they think `.2f` cuts like `int()`; it rounds.
2. "`print("A", "B", sep="")`, then `print("C", end="*")`, `print("D")`?" → **`AB`, then `C*D`**. Wrong lines show `sep` and `end` mixed up.
3. "Why does `print("Rs", 540)` work but `print("Rs " + 540)` fail?" → **commas let `print()` convert; `+` cannot join str and int (TypeError)**.

::: misconception
Three f-string slips to show once: `f"{total.2f}"` (missing colon) → SyntaxError; `f"{total:2f}"` (missing dot) → `541.500000`, 2 is a width; `f"{'541.5':.2f}"` → `ValueError: Unknown format code 'f'`, the unconverted-`input()` problem again.
:::

**Check before moving on.** "Output of `print(2026, 11, 27, sep="/")`?" (`2026/11/27`)

**Assign.**

- **Easy:** Practice Q7, and the departure "Your turn" (`Departure 6:5`, `Fare: Rs 850.00`).
- **Core:** Practice Q10 (`result.py`), in pairs. *Rubric (5): `input()` and conversions (1.5), total and percentage (1.5), f-string with `.2f` (1), correct sample run (1).*
- **Stretch:** Change `receipt.py` to your own canteen order: date with `sep="-"`, `end=""`, and every price with `.2f`.

**Use.** Notes 2.7, Figure 2.8, three-ways table, worked example "Printing a canteen receipt" · Exam: Q7, Q10, Q11, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.8 eval() and safety

*60 min · Session 5 (lab) · Hard*

::: keyidea
`eval()` evaluates a string as a Python **expression**. Handy for your own experiments; **never** use it on text from users you do not trust. To read numbers, use `int()` or `float()`.
:::

**Open with.** A student wants a calculator: the user types `3 * 180 + 2 * 120`. `int()` cannot read it. Is there a function that calculates text?

**Board example.** Draw Figure 2.9. Run `eval("2 + 3 * 4")` → `14`, `eval("10 / 4")` → `2.5`, `type(eval("25"))` → `int`, `eval("x = 5")` → SyntaxError (a statement). Students run `calc.py` with `3 * 180 + 2 * 120` → `780`. Then, **on the projector only**, type `__import__("os").listdir()`: it lists your files. "A stranger just looked inside my folder." Show the `int()`/`float()`/`eval()` table.

**Ask the class.**

1. ConcepTest 4: a lab quiz used by every student asks "7 / 2?". Which line reads the answer? → **`float(input())`**. `eval` means "accepts more is better"; `int` cannot read `3.5`; `input() + 0` is a TypeError.
2. "`eval("100 - 15 * 2")`: value and type?" → **70, int**. 170 means they forgot that `*` comes first.
3. "Why does `eval("total = 500")` fail?" → **an assignment is a statement, not an expression**.

::: misconception
"`eval(input())` is a better `int(input())`." Accepting more is exactly the danger. Analogy: `int()` lets a stranger use only your phone's calculator; `eval()` hands them the unlocked phone. Do the demo yourself; students must not try other expressions on lab machines.
:::

**Check before moving on.** "What does `eval("10 - 2 * 3")` return?" (4, int)

**Assign.**

- **Easy:** Practice Q12, and the 2.8 "Your turn" predictions.
- **Core:** Practice Q15 in pairs: find every error in the junior's script, fix it, and run 4 notebooks at 65.50 to get `Rs 262.00`. *Rubric (10): `class` (1.5), `eval` risk (2), `price` str (1.5), `+` join (1), program and run (2.5), running it (1.5).*
- **Stretch:** Unit assignment "Mobile recharge receipt" (`recharge.py`, 13% service charge, `.2f`, why no `eval()`).

**Use.** Notes 2.8, Figure 2.9, converter table, worked example "A one-line calculator" · Exam: Q12, Q14, Q15.
