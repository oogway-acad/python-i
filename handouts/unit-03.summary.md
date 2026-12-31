# Unit 3: Operators — Summary

## Big ideas

- An operator acts on operands. `/` always gives a `float`; `//` rounds **down** (`-7 // 2` is `-4`); `%` gives the remainder, with the divisor's sign; `(a // b) * b + a % b` always equals `a`.
- Higher precedence goes first; ties go left to right, except `**`, which goes right to left (`2 ** 3 ** 2` is `512`; `-2 ** 2` is `-4`).
- Bitwise operators work column by column on binary; `x << n` is `x * 2 ** n`, `x >> n` is `x // 2 ** n`, `~x` is `-(x + 1)`.
- `x += 5` means `x = x + 5`. Relational operators give `True` or `False`, can be chained, and compare strings by code point.
- `and` and `or` short-circuit and return an operand; `0`, `0.0`, `""`, `None` and `False` are falsy.

## Key terms

| Term | Meaning |
|--------------------------|----------------------------------------------------------------|
| Operator / operand | a symbol for an operation / a value it works on |
| Binary / unary operator | an operator with two operands / one operand |
| Floor division (`//`), modulo (`%`) | division rounded down to a whole number / the remainder after it |
| Precedence / associativity | which operator is done first / the order for operators of equal precedence |
| Bit, bitwise operator | a single 0 or 1; an operator that works on integers bit by bit |
| Two's complement | negative integers in binary; with 8 bits the leftmost bit is worth -128 (Python's bitwise operators act as if it were used) |
| Compound assignment | an operator such as `+=` that operates and assigns in one step |
| Relational operator | compares two values and gives `True` or `False` |
| Lexicographic order, code point | dictionary order; a character's Unicode number (`ord()`) |
| Boolean operator | `and`, `or`, `not` |
| Truthy / falsy | counts as true / false in a condition |
| Short-circuit evaluation | stopping as soon as the result is known |

## Algorithms and code at a glance

- **Negative `//` and `%`:** find `a // b` by going *left* on the number line; then `a % b = a - (a // b) * b`. `-7 // 2` = `-4`, `-7 % 2` = `1`; check (-4) × 2 + 1 = -7.
- **Minutes to hours:** `hours = minutes // 60`, `left = minutes % 60`; 415 gives `6 hours 55 minutes`.
- **Step by step:** `2 + 3 * 4 ** 2 // 5 - 1` → `4 ** 2` = 16 → `3 * 16` = 48 → `48 // 5` = 9 → `2 + 9 - 1` = 10.
- **Bits:** `12` = `1100`, `10` = `1010`: `&` 8, `|` 14, `^` 6; `12 << 2` = 48, `12 >> 2` = 3; `~12` = -13.
- **Updating:** `balance = 500`, `+= 200`, `-= 150`, `*= 2`, `//= 3` → 700, 550, 1100, 366.
- **Conditions:** `60 <= marks < 80`; `gpa >= 3.6 and income < 500000 or player`; `n != 0 and 100 / n > 5` never divides by zero.

| Level | Operators | Associativity |
|----------|----------------------------------------------|---------------|
| 1 (highest) | `( )` | inside first |
| 2 | `**` | right-to-left |
| 3 | unary `+x`, `-x`, `~x` | right-to-left |
| 4, 5 | `* / // %`, then `+ -` | left-to-right |
| 6, 7, 8, 9 | `<< >>`, then `&`, then `^`, then \| | left-to-right |
| 10 | `== != < > <= >=`, `in`, `is` | chained |
| 11, 12, 13 | `not`, then `and`, then `or` (lowest) | `not` right-to-left |

## Mistakes to avoid

- "`//` cuts off the decimal, so `-7 // 2` is `-3`." No: it rounds down, to `-4`. `int(-3.5)` is the one that gives `-3`.
- "BODMAS: `8 / 2 * 4` is `1.0`." No: `/` and `*` share a level and go left to right: `16.0`.
- "`2 ^ 3` is 8." No: `^` is XOR, giving `1`. Power is `**`.
- "`x =+ 5` adds 5." No: it is `x = +5`, with no error message. Write `+=`.
- "`and`/`or` always give `True` or `False`." No: `3 and 0 or "Guest"` gives `'Guest'`.
- "`"10" < "9"` is `False`." No: strings compare by character; convert input with `int()` first.

## Exam checklist

- I can write the output of `print(17 // 5, 17 % 5, 17 / 5)`, find and justify `-7 // 2` and `-7 % 2`, explain why `2 ** 3 ** 2` is 512, find `~12` and `12 >> 2`, and define short-circuit evaluation. *(2 marks)*
- I can explain the arithmetic operators, evaluate `5 + 2 * 3 ** 2 // 4 % 5 - 1` step by step, work the bitwise operators for `a = 6`, `b = 3`, and write the fewest-notes program for 1234. *(5 marks)*
- I can explain relational and Boolean operators in full, give the precedence table and evaluate mixed expressions, and find and fix the four operator bugs in the momo-shop program. *(10 marks)*
