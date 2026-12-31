# Unit 2: Data Types, Input/ Output — Summary

## Big ideas

- Python's character set is Unicode; capital and small letters are different (`ord("A")` 65, `ord("a")` 97).
- Every value is an object with a type: `int`, `float`, `complex`, `bool`, `str`, `NoneType`; `type()` shows it. Lists, sets and dicts are mutable; numbers, strings and tuples are immutable.
- Python reads code as tokens: keywords, identifiers, literals, operators and delimiters. A variable is a name that refers to an object; assignment evaluates the right side first, then binds the name.
- `input()` always returns a `str`: convert with `int()` or `float()`; invalid text raises a ValueError.
- `print()` joins values with `sep` and ends with `end`; f-strings such as `f"Rs {total:.2f}"` format output. `eval()` runs a string as an expression: never use it on untrusted input.

## Key terms

| Term | Meaning |
|--------------------------|----------------------------------------------------------------|
| Character set / Unicode | all characters allowed in a program / a world standard giving every character a number |
| Data type | a kind of value, which decides the possible values and actions |
| Mutable / immutable | can / cannot be changed after creation |
| Token | the smallest meaningful unit of a program |
| Keyword / identifier | a reserved word such as `if` / a name chosen by the programmer |
| Literal | a fixed value written in the code, such as `180` or `"momo"` |
| Delimiter | a symbol that separates or groups code, such as `(` `,` `=` |
| Variable / reference | a name that refers to a value / the link from a name to its object |
| Type conversion | making a value of one type from a value of another (`int()`, `float()`, `str()`) |
| TypeError / ValueError / NameError | action on the wrong type / right type, unsuitable content / name with no value |
| sep, end | `print()` options: text between values, text after the last value |
| f-string | a string starting with `f` in which `{expression}` is replaced by its value |

## Algorithms and code at a glance

- **Identifier rules:** only letters, digits and `_`; no digit first; not a keyword; no spaces or symbols such as `-` `$`; any length, case matters. `2nd_year`, `my-name`, `class` are invalid.
- **Assignment forms:** simple `x = 10`; multiple `x, y = 10, 20` (counts must match); chained `x = y = 0`; swap `x, y = y, x` (right side evaluated first, so no temporary variable).
- **Reading input:** counting? `plates = int(input("Number of plates: "))`. Money or measures? `price = float(input("Price: "))`. For `"12.5"` to 12: `int(float(...))`.
- **Formatting:** `print(2026, 11, 27, sep="-")` → `2026-11-27`; `print("Loading", end="...")`; `f"Rs {total:.2f}"`, `"Rs {:.2f}".format(total)` and `format(total, ".2f")` all give `Rs 541.50`-style output. `.2f` rounds.

| Function | Accepts | For `"25"` | For `"2 + 3"` | Safe with any user? |
|--------------|----------------------|--------------|----------------|----------------------|
| `int()` | whole-number text | `25` | ValueError | yes |
| `float()` | number text | `25.0` | ValueError | yes |
| `eval()` | any expression | `25` | `5` | no |

## Mistakes to avoid

- "`25` and `"25"` are the same." No: `"25" + 1` is a TypeError. Check with `type()`.
- "`print` is a keyword." No: it is an identifier, so `print = 5` breaks `print()`.
- "`balance = balance - 450` is impossible." No: `=` means calculate the right side, then bind; `==` tests equality.
- "If the user types a number, `input()` gives a number." No: it always returns a `str`; convert it.
- "`int()` rounds." No: `int(12.9)` is 12, and `int("12.5")` is a ValueError.
- "`eval(input())` is better because it accepts more." No: it also accepts code.

## Exam checklist

- I can define a token and name its five kinds, state four identifier rules, judge names such as `2nd_sem` and `total-marks`, and say what `int("72.5")` does and why. *(2 marks)*
- I can explain the core data types with `type()`, multiple and chained assignment and swapping, write `result.py` with a `.2f` f-string, and explain `eval()` and its danger. *(5 marks)*
- I can explain every kind of token with examples, explain `input()` and `print()` in full with a bill program, and review and fix a billing script that misuses `class`, `eval()` and `input()`. *(10 marks)*
