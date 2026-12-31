# Unit 2: Data Types, Input/ Output

## Session 1: Character set and core data types (2.1, 2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The {{character set}} is all the characters that may appear in a program. Python 3 uses {{Unicode}}, which gives every character of every language its own number.

**2.** `ord("A")` gives {{65}} and `ord("a")` gives {{97}}. `chr(2325)` gives {{'क'}}. Because `A` and `a` are different, Python is {{case-sensitive}}.

**3.** The five groups of the character set: letters, digits, special symbols, {{whitespace}} (space, tab, newline) and other Unicode characters.

**4.** Complete the table.

| Value | `type()` shows | Value | `type()` shows |
|---------------|------------------------|---------------|------------------------|
| `25` | {{int}} | `True` | {{bool}} |
| `180.5` | {{float}} | `"25"` | {{str}} |
| `3 + 4j` | {{complex}} | `None` | {{NoneType}} |

**5.** `0.1 + 0.2` shows {{0.30000000000000004}}, because floats are stored in {{binary}}. `True + True` gives {{2}}.

**6.** A student record: the phone number `"9841234567"` should be a {{str}}, because you never do {{arithmetic}} with it. The scholarship, not decided yet, is {{None}}.

**7.** A list is {{mutable}}; a string is {{immutable}}. `city[0] = "P"` gives a {{TypeError}}.

**8.** Why is `25 + 1` fine but `"25" + 1` an error?

::: answer 3
`25` is an int, so `25 + 1` gives 26. `"25"` is a str (text), and `+` cannot join a string and an int, so Python raises a TypeError.
:::

## Session 2: Tokens and variables (2.3, 2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{token}} is the smallest meaningful unit of a program. The five kinds: keywords, {{identifiers}}, {{literals}}, operators and {{delimiters}}.

**2.** A {{keyword}} has a fixed meaning and cannot be a name. Python 3.12 has {{35}} of them; only `False`, `None` and `True` start with a capital.

**3.** Identifier rules: only letters, digits and {{_}}; do not start with a {{digit}}; do not use a keyword; no spaces or symbols such as `-`. `my-name` fails because `-` is read as {{minus}}.

**4.** Split `discount = price * 0.1` into tokens.

| Token | Kind |
|------------|--------------------|
| `discount` | identifier |
| `=` | {{delimiter}} |
| `price` | {{identifier}} |
| `*` | {{operator}} |
| `0.1` | {{literal}} |

**5.** `print` is not a keyword; it is an {{identifier}}. After `print = 5`, `print("Hi")` gives a {{TypeError}}.

**6.** A {{variable}} is a name that refers to a value in memory. Typing `Plates` when only `plates` exists gives a {{NameError}}. The type belongs to the {{object}}, not to the name: this is dynamic typing.

**7.** Trace `balance.py`: `balance = 2000`, then `balance = balance - 450`, then `balance = balance - 380`. After Monday: {{1550}}. After Tuesday: {{1170}}.

**8.** Explain what `=` means in `balance = balance - 450`. Why is it not impossible?

::: answer 3
In Python `=` means: calculate the right side with the current value (2000 − 450 = 1550), then make the name on the left refer to the result. It is not "equals" as in mathematics; the equality test is `==`.
:::

## Session 3: Assignment, input() and conversion (2.5, 2.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In an assignment, Python first evaluates the {{right}} side, then binds the name on the left.

**2.** Swap `a` and `b` in one line: {{a, b = b, a}}. `a, b = 1, 2, 3` gives a {{ValueError}}. `total = discount = tax = 0` is {{chained}} assignment.

**3.** `input()` always returns a {{str}}, even when the user types digits. With `"19"`, `age + 1` gives a {{TypeError}}.

**4.** Predict, then run. Write the value and type, or the error name.

| Line | Result |
|--------------------------|--------------------------|
| `"7" * 3` | `'777'`, str |
| `int(" 25 ")` | {{25, int}} |
| `int(12.9)` | {{12, int}} |
| `int("12.5")` | {{ValueError}} |
| `int(float("12.5"))` | {{12, int}} |
| `float("25")` | {{25.0, float}} |
| `int("2 + 3")` | {{ValueError}} |

**5.** Complete `momo_bill.py`:

```python
plates = {{int}}(input("Number of plates: "))
price = {{float}}(input("Price per plate (Rs): "))
total = plates * price
print("Total bill: Rs", total)
```

With 3 and 180.50 it prints `Total bill: Rs` {{541.5}}.

**6.** Why does `int(12.9)` work but `int("12.9")` fail?

::: answer 3
On a number, `int()` removes the decimal part, so `int(12.9)` gives 12. On text, `int()` can only read whole-number text; `"12.9"` is not, so it raises a ValueError. Use `int(float("12.9"))`.
:::

## Session 4: print() and f-strings (2.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In `print()`, {{sep}} is the text between values (default a space) and {{end}} is the text after the last value (default a newline).

**2.** Write the output.

| Code | Output |
|----------------------------------------------|--------------------------|
| `print("Ram", "Sita", "Hari", sep=", ")` | {{Ram, Sita, Hari}} |
| `print(2026, 11, 27, sep="-")` | {{2026-11-27}} |
| `print("Loading", end="...")` then `print("done")` | {{Loading...done}} |

**3.** The escape sequence {{`\n`}} is a newline and {{`\t`}} is a tab.

**4.** With `total = 541.5`, complete the table.

| Type this | Python shows |
|--------------------------|--------------------------|
| `"Rs {total}"` | `'Rs {total}'` |
| `f"Rs {total}"` | {{'Rs 541.5'}} |
| `f"Rs {total:.2f}"` | {{'Rs 541.50'}} |
| `f"Rs {3 * 180}"` | {{'Rs 540'}} |

**5.** `.2f` means a float with {{2}} digits after the decimal point. It {{rounds}}: `f"{22 / 7:.3f}"` gives {{'3.143'}}.

**6.** `"Rs {:.2f}".format(541.5)` gives {{'Rs 541.50'}}, and the built-in `format(541.5, ".2f")` gives {{'541.50'}}.

**7.** Why does `print("Rs", 540)` work while `print("Rs " + 540)` fails?

::: answer 3
With a comma, `print()` converts each value to text itself and joins them with a space. With `+`, Python must first join `"Rs "` and `540`, but `+` cannot join a str and an int: TypeError.
:::

## Session 5: eval() and safety; unit review (2.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `eval(text)` treats the string as a Python {{expression}}, evaluates it and returns the result.

**2.** Complete.

| Code | Result |
|--------------------------|--------------------------|
| `eval("2 + 3 * 4")` | {{14}} |
| `eval("10 / 4")` | {{2.5}} |
| `type(eval("25"))` | {{<class 'int'>}} |
| `eval("x = 5")` | {{SyntaxError}} |

**3.** `eval("x = 5")` fails because `x = 5` is a {{statement}}, not an expression.

**4.** In `calc.py`, a user typed `print("Your program is not safe!")`. The program ran the {{user's}} code. Rule: never `eval()` text from users you do not {{trust}}.

**5.** To read a number, use {{int}}`(input())` or {{float}}`(input())`. To read a list from text, use the safe {{ast.literal_eval()}}.

**6.** Fix the junior's line `qty = eval(input("Quantity: "))`: {{qty = int(input("Quantity: "))}}. Check: 4 notebooks at Rs 65.50 gives `Rs` {{262.00}}.

**7.** A friend says "`eval(input())` is better than `int(input())`, because it accepts more." Do you agree? Explain.

::: answer 3
No. "Accepts more" is the danger: `eval()` also accepts code, so any user could make the program run their own code, for example to read or delete files. `int()` and `float()` accept only numbers.
:::
