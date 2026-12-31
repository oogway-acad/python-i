# Unit 3: Operators

## Session 1: Arithmetic operators (3.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** An {{operator}} is a symbol that tells Python to do an operation. In `7 + 2`, `7` and `2` are the {{operands}}. `-2` uses a {{unary}} operator (one operand).

**2.** Complete the table. `/` always gives a {{float}}.

| Expression | Result | Expression | Result |
|---------------|------------------------|---------------|------------------------|
| `17 / 5` | {{3.4}} | `10 / 2` | {{5.0}} |
| `17 // 5` | {{3}} | `7.5 // 2` | {{3.0}} |
| `17 % 5` | {{2}} | `2 ** -1` | {{0.5}} |

**3.** Complete `journey.py`. With 415 it prints `6 hours 55 minutes`.

```python
minutes = int(input("Journey time in minutes: "))
hours = minutes {{//}} 60    # complete hours
left = minutes {{%}} 60      # minutes left over
print(hours, "hours", left, "minutes")
```

**4.** The rule: `a = (a // b) * b + a % b`. `//` always rounds {{down}}, so `-7 // 2` is {{-4}} and `-7 % 2` is {{1}}. Check: (-4) × 2 + 1 = -7. The result of `%` has the same sign as the {{divisor}}. `int(-3.5)` is {{-3}}.

**5.** Number line pairs.

| `a, b` | `a / b` | `a // b` | `a % b` |
|---------------|---------------|---------------|---------------|
| `19, 4` | 4.75 | {{4}} | {{3}} |
| `-19, 4` | -4.75 | {{-5}} | {{1}} |
| `19, -4` | -4.75 | {{-5}} | {{-1}} |
| `-19, -4` | 4.75 | {{4}} | {{-3}} |

**6.** `"Ram" + "Hari"` gives {{'RamHari'}} (concatenation) and `"5" * 3` gives {{'555'}}. Why does `price = input("Price: ")` then `print(price * 2)` show `9090` when the user types 90?

::: answer 3
`input()` returns a `str`, so `price` is the text `"90"`. `*` on a string repeats it, giving `9090`. Fix: `price = int(input("Price: "))`; then `price * 2` is `180`.
:::

## Session 2: Precedence, and bitwise operators (3.2, 3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Precedence}} decides which kind of operator is done first. {{Associativity}} decides the order when two operators have the same level. Most go left to right; {{`**`}} goes right to left.

**2.** `8 / 2 * 4` gives {{16.0}}. `2 ** 3 ** 2` gives {{512}}. `-2 ** 2` gives {{-4}}, because it means `-(2 ** 2)`.

**3.** Evaluate `2 + 3 * 4 ** 2 // 5 - 1`.

| Step | Work | Expression now |
|------|------------------------|--------------------------------|
| 1 | `4 ** 2` = `16` | `2 + 3 * 16 // 5 - 1` |
| 2 | {{3 * 16 = 48}} | {{2 + 48 // 5 - 1}} |
| 3 | {{48 // 5 = 9}} | {{2 + 9 - 1}} |
| 4 | {{2 + 9 = 11; 11 - 1}} | {{10}} |

**4.** To average 78, 85 and 92, write {{(78 + 85 + 92) / 3}}, which gives {{85.0}}.

**5.** `bin(12)` gives {{'0b1100'}}. Complete the columns.

| | 8 | 4 | 2 | 1 | Value |
|------------|------|------|------|------|-----------|
| `12` | 1 | 1 | 0 | 0 | 12 |
| `10` | 1 | 0 | 1 | 0 | 10 |
| `12 & 10` | {{1}} | {{0}} | {{0}} | {{0}} | {{8}} |
| `12` \| `10` | {{1}} | {{1}} | {{1}} | {{0}} | {{14}} |
| `12 ^ 10` | {{0}} | {{1}} | {{1}} | {{0}} | {{6}} |

**6.** `x << n` equals `x *` {{2 \*\* n}}, so `12 << 2` is {{48}}. `x >> n` equals `x //` {{2 \*\* n}}, so `12 >> 2` is {{3}}.

**7.** A student says `2 ^ 3` is 8. Is that right? Explain.

::: answer 3
No. In Python `^` is bitwise XOR: `10` XOR `11` is `01`, so `2 ^ 3` is `1`. The power operator is `**`: `2 ** 3` is `8`.
:::

## Session 3: ~, assignment, relational and Boolean operators (3.3, 3.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `~` flips every bit. With 8 bits, `12` = `00001100` and `~12` = {{11110011}}. In two's complement the leftmost bit is worth {{-128}}, so this is {{-13}}. The rule: `~x =` {{-(x + 1)}}, so `~7` is {{-8}}.

**2.** `x += 5` means {{x = x + 5}}. `x =+ 5` stores {{5}} and loses the old value.

**3.** Trace `savings.py`.

| Line | `balance` |
|----------------------|------------|
| `balance = 500` | 500 |
| `balance += 200` | {{700}} |
| `balance -= 150` | {{550}} |
| `balance *= 2` | {{1100}} |
| `balance //= 3` | {{366}} |

**4.** `=` {{stores}} a value; `==` {{asks}} whether two values are equal. `5 == 5.0` is {{True}}. With `marks = 72`, `60 <= marks < 80` is {{True}}.

**5.** `ord("Z")` is 90 and `ord("a")` is 97, so `"Zebra" < "apple"` is {{True}}. `"10" < "9"` is {{True}}.

**6.** The falsy values are `False`, `0`, `0.0`, {{""}} and `None`. `bool("0")` is {{True}}. `0 and 5` gives {{0}}; `"" or "Guest"` gives {{'Guest'}}.

**7.** `n = 0`. Why does `n != 0 and 50 / n > 2` give no error?

::: answer 3
`n != 0` is `False`. `and` short-circuits: when the left side is falsy, Python returns it and never works out the right side, so the division by zero never runs.
:::
