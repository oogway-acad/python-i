# Unit 3: Operators

## Learning objectives
By the end of this unit you will be able to:

1. Use the arithmetic operators, including `//`, `%` and `**`, with positive and negative numbers. *(Apply)*
2. Evaluate an expression step by step using precedence and associativity. *(Apply)*
3. Calculate the results of the bitwise operators `&`, `|`, `^`, `~`, `<<` and `>>` by working in binary. *(Apply)*
4. Rewrite assignments with compound operators such as `+=`. *(Apply)*
5. Write conditions with relational and Boolean operators, and explain short-circuit evaluation. *(Understand, Apply)*
6. Find and correct operator mistakes in a short program. *(Analyse)*

## Before you start
This unit builds on:

- The types `int`, `float`, `str` and `bool`, and variables (Unit 2).
- `input()`, which returns a `str`, and `int()`, `float()` and `eval()` (Unit 2).
- Expressions, interactive mode and script mode (Unit 1).

::: check
1. Name the type of each value: `25`, `25.0`, `"25"`, `True`.
2. A program runs `age = input("Age: ")` and the user types `18`. What is the type of `age`? How do you get the number 18 instead?
3. In interactive mode, `24 * 7` shows `168`. What must you write in a script to see the same result?
:::

## The big picture
A momo shop in Thamel sells a plate for Rs 180. The owner wants a program that works out the bill, gives regular customers a discount, and counts how many full plates 125 momos make. Each job needs **operators**: symbols that calculate, compare and combine values.

This unit teaches Python's operators and the rules for which runs first.

```mermaid
%% caption: Figure 3.1 — Concept map of Unit 3
mindmap
  root((Operators))
    Arithmetic
      + - * /
      // and %
      **
    Precedence
      Which runs first
      Associativity
    Bitwise
      & | ^ ~
      << >>
    Assignment
      += -= *= and others
    Relational
      == != < >
    Boolean
      and or not
```

## 3.1 Arithmetic Operators
A bus from Kathmandu to Pokhara takes 415 minutes. How many hours and minutes is that? Python finds it in one line, if you know two special operators.

::: definition
An **operator** is a symbol that tells Python to do an operation, such as `+` (add). You met operators as a kind of token in Unit 2.

An **operand** is a value that an operator works on. In `7 + 2`, the operator is `+` and the operands are `7` and `2`.

A **binary operator** takes two operands (`7 - 2`). A **unary operator** takes one operand (`-2`).

**Arithmetic operators** do mathematical calculations on numbers.

**Floor division** `a // b` divides, then takes the **floor**: the nearest whole number *less than or equal to* the exact answer.

**Modulo** `a % b` gives the **remainder** left after floor division.

**Concatenation** means joining two strings into one with `+`.
:::

In plain words: operators are the action words; operands are the things they act on.

### The seven arithmetic operators

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | addition | `17 + 5` | `22` |
| `-` | subtraction | `17 - 5` | `12` |
| `*` | multiplication | `17 * 5` | `85` |
| `/` | true division | `17 / 5` | `3.4` |
| `//` | floor division | `17 // 5` | `3` |
| `%` | modulo (remainder) | `17 % 5` | `2` |
| `**` | exponent (power) | `17 ** 2` | `289` |

Notice three rules about the **type** of the result:

1. `/` always gives a `float`, even when the answer is whole: `10 / 2` is `5.0`.
2. `+`, `-`, `*`, `//`, `%` and `**` give an `int` when both operands are `int`.
3. If either operand is a `float`, the result is a `float`: `7.5 // 2` is `3.0`.

```mermaid
%% caption: Figure 3.2 — Is the result int or float?
flowchart TD
  A{Operator is / ?} -->|Yes| F[float]
  A -->|No| B{Any float operand?}
  B -->|Yes| F
  B -->|No| I[int]
```

(One exception: `**` with a negative power gives a `float`, so `2 ** -1` is `0.5`.)

### Floor division and modulo
Floor division and modulo always fit together:

$$ a = (a \,//\, b) \times b + (a \,\%\, b) $$

Here $a$ is the dividend and $b$ the divisor (not 0). For 17 and 5: $3 \times 5 + 2 = 17$.

### Negative numbers: floor means "go down"
For positive numbers, `//` simply drops the fraction. Negative numbers need care. `-7 / 2` is `-3.5`, which lies between `-4` and `-3`. The floor is `-4`, the whole number *below* it.

```python
>>> -7 / 2
-3.5
>>> -7 // 2
-4
>>> -7 % 2
1
```

Check with the rule: $(-4) \times 2 + 1 = -7$. In Python, the result of `%` always has the same sign as the divisor `b` (or is 0): `7 % -2` is `-1`.

### Division by zero and operators on strings
Dividing by zero with `/`, `//` or `%` is an error: `10 / 0` stops the program with the message `ZeroDivisionError: division by zero`.

Two arithmetic symbols also work on strings: `+` does concatenation, and `*` repeats a string:

```python
>>> "Ram" + "Hari"
'RamHari'
>>> "5" * 3
'555'
```

`"5" * 3` is `'555'`, not `15`, because `"5"` is text. Remember this when you use `input()`.

::: {.example title="Hours and minutes for a bus journey"}
Write a program that reads a journey time in minutes and prints it in hours and minutes.

1. **Read a number.** `input()` returns a `str`, so wrap it in `int()` (Unit 2).
2. **Whole hours.** An hour has 60 minutes, so `minutes // 60` gives the complete hours.
3. **Minutes left over.** `minutes % 60` gives the remainder.
4. **Print both.**

```python
# journey.py - minutes to hours and minutes
minutes = int(input("Journey time in minutes: "))
hours = minutes // 60    # complete hours
left = minutes % 60      # minutes left over
print(hours, "hours", left, "minutes")
```

Output, when the user types 415:

```text
Journey time in minutes: 415
6 hours 55 minutes
```

Check: $6 \times 60 + 55 = 415$.
:::

::: try
Convert 3725 seconds to hours, minutes and seconds. Step 1: `3725 // 3600` gives `1` hour (3600 seconds each). Step 2: `3725 % 3600` leaves `125` seconds. Now use `//` and `%` with 60 on `125`.
:::

::: misconception
"`//` just cuts off the decimal part, so `-7 // 2` is `-3`." It is tempting because this is true for positive numbers. But `//` always rounds *down*, not towards zero, so `-7 // 2` is `-4`. (`int()` is the one that cuts off: `int(-3.5)` is `-3`.)
:::

::: keyidea
`/` always gives a float; `//` divides and rounds down; `%` gives the remainder, and `(a // b) * b + a % b` always equals `a`.
:::

::: check
1. Without running it, write the output of `print(23 // 4, 23 % 4, 23 / 4)`.
2. Explain why `-9 // 4` is `-3` and not `-2`.
3. A student writes `price = input("Price: ")` and then `print(price * 2)`. She types `90` and sees `9090`. What went wrong?
:::

## 3.2 Operator Precedence and Associativity
What is `2 + 3 * 4`? Add first and you get 20; multiply first and you get 14. Python follows fixed rules, and says 14.

::: definition
**Operator precedence** is the rule that decides which operator is done first when an expression has different operators. An operator with *higher* precedence is done first.

**Associativity** is the rule that decides the order when an expression has two operators of the *same* precedence. Most operators are **left-to-right** (left-associative); `**` is **right-to-left** (right-associative).
:::

In plain words: precedence is "which kind of operator goes first"; associativity is "which side goes first when there is a tie".

### The precedence table
This table lists every operator in this unit, from highest precedence (done first) to lowest. Operators in one row have the same precedence.

| Level | Operators | Meaning | Associativity |
|---|---|---|---|
| 1 (highest) | `( )` | brackets | (inside first) |
| 2 | `**` | power | right-to-left |
| 3 | `+x`, `-x`, `~x` | unary plus, unary minus, bitwise NOT | right-to-left |
| 4 | `*`, `/`, `//`, `%` | multiply, divide, floor divide, modulo | left-to-right |
| 5 | `+`, `-` | add, subtract | left-to-right |
| 6 | `<<`, `>>` | shifts | left-to-right |
| 7 | `&` | bitwise AND | left-to-right |
| 8 | `^` | bitwise XOR | left-to-right |
| 9 | `\|` | bitwise OR | left-to-right |
| 10 | `==`, `!=`, `<`, `>`, `<=`, `>=`, `in`, `not in`, `is`, `is not` | comparisons, membership, identity | chained |
| 11 | `not` | Boolean NOT | right-to-left |
| 12 | `and` | Boolean AND | left-to-right |
| 13 (lowest) | `or` | Boolean OR | left-to-right |

Assignment (`=`, `+=`) is not in the table: Python works out the whole right side first, then stores the result. Topics 3.3 and 3.4 explain the later rows.

### Left-to-right associativity
`*`, `/`, `//` and `%` share one level, so in `8 / 2 * 4` Python works from the left:

```python
>>> 8 / 2 * 4
16.0
```

That is `(8 / 2) * 4 = 16.0`, not `8 / (2 * 4) = 1.0`.

### Right-to-left: the power operator
`**` works from the *right*, just as in mathematics, where $2^{3^2}$ means $2^{(3^2)}$:

```python
>>> 2 ** 3 ** 2
512
>>> (2 ** 3) ** 2
64
```

`2 ** 3 ** 2` is `2 ** (3 ** 2) = 2 ** 9 = 512`.

### Unary minus and power
`**` has higher precedence than a unary minus on its *left*. So `-2 ** 2` means `-(2 ** 2)`:

```python
>>> -2 ** 2
-4
>>> (-2) ** 2
4
>>> 2 ** -1
0.5
```

In `2 ** -1`, the minus is on the *right* of `**`, so it belongs to the `1`: the power is $-1$, giving $2^{-1} = 0.5$.

Only `**` beats unary minus. Unary minus is above `*`, `/`, `//` and `%`, so `-7 // 2` means `(-7) // 2`, which is `-4` (3.1).

::: {.example title="Evaluating an expression step by step"}
Find the value of `2 + 3 * 4 ** 2 // 5 - 1`.

1. **Find the highest operator.** `**` (level 2): `4 ** 2` = `16`. The expression is now `2 + 3 * 16 // 5 - 1`.
2. **Next level: `*` and `//` (level 4), left to right.** `3 * 16` = `48`, giving `2 + 48 // 5 - 1`.
3. **Still level 4.** `48 // 5` = `9` (48 ÷ 5 = 9.6, rounded down). Now `2 + 9 - 1`.
4. **Level 5: `+` and `-`, left to right.** `2 + 9` = `11`, then `11 - 1` = `10`.

```python
>>> 2 + 3 * 4 ** 2 // 5 - 1
10
```
:::

Figure 3.3 shows the order of the steps, from first (bottom) to last (top).

```mermaid
%% caption: Figure 3.3 — Order of steps for 2 + 3 * 4 ** 2 // 5 - 1
flowchart BT
  P["4 ** 2 = 16"] --> M["3 * 16 = 48"]
  M --> D["48 // 5 = 9"]
  D --> A["2 + 9 = 11"]
  A --> S["11 - 1 = 10"]
```

::: {.example title="Average marks: why brackets matter"}
Bina scored 78, 85 and 92. Her friend writes `78 + 85 + 92 / 3` to find the average.

1. **Apply precedence.** `/` is higher than `+`, so Python does `92 / 3` = `30.666...` first.
2. **Then add.** `78 + 85 + 30.666...` = `193.666...`: not an average.
3. **Fix with brackets** (highest precedence): `(78 + 85 + 92) / 3` = `255 / 3` = `85.0`.

```python
>>> 78 + 85 + 92 / 3
193.66666666666666
>>> (78 + 85 + 92) / 3
85.0
```
:::

::: {.interactive file="operator-precedence.html"}
On paper, number the operators in `-2 ** 2 + 20 // 3 * 2` in the order Python does them, and find the final value. Then type the expression on the page and press Step to check each number.
:::

::: try
Evaluate `20 - 6 // 4 * 3 + 2 ** 3 ** 0` step by step. Step 1: the highest operator is `**`, and it works right-to-left, so first find `3 ** 0` = `1`, then `2 ** 1` = `2`. The expression is now `20 - 6 // 4 * 3 + 2`. Finish the steps.
:::

::: misconception
"BODMAS says division comes before multiplication, so `8 / 2 * 4` is `8 / 8 = 1.0`." It is tempting because D comes before M. But division and multiplication have the *same* level, and ties go left to right, so the answer is `16.0`. When in doubt, add brackets.
:::

::: keyidea
Python does higher-precedence operators first; on a tie it goes left to right, except `**`, which goes right to left.
:::

::: check
1. Evaluate `10 - 4 % 3 * 2 ** 2` step by step.
2. Explain why `-3 ** 2` gives `-9`. How would you write it to get `9`?
3. A student writes `100 / 10 * 2` and expects `5.0`. What does Python give, and why?
:::

## 3.3 Bitwise Operator
Inside the computer, every number is a row of 0s and 1s. Sometimes you want to change those 0s and 1s directly: for example, to switch one light on without touching the others. Bitwise operators do this.

::: definition
A **bit** (binary digit) is a single 0 or 1.

The **binary** number system writes numbers with only the digits 0 and 1. Each place is worth twice the place to its right: 1, 2, 4, 8, 16, …

A **bitwise operator** works on the binary form of integers, one bit position at a time.
:::

In plain words: a bitwise operator lines up two numbers in binary and combines them column by column.

### Binary in Python
In binary, `1100` means $1 \times 8 + 1 \times 4 + 0 \times 2 + 0 \times 1 = 12$. `bin()` shows a number in binary as a string starting with `0b` ("this is binary"). You can also type binary numbers with `0b`:

```python
>>> bin(12)
'0b1100'
>>> 0b1100
12
```

### The six bitwise operators
For each column of bits, the operators follow these rules:

| Operator | Name | A bit in the result is 1 when… |
|---|---|---|
| `&` | bitwise AND | both bits are 1 |
| `\|` | bitwise OR | at least one bit is 1 |
| `^` | bitwise XOR (exclusive OR) | the two bits are different |
| `~` | bitwise NOT (unary) | the bit is 0 (every bit flips; see below) |
| `<<` | left shift | (bits move left; 0s come in on the right) |
| `>>` | right shift | (bits move right; the rightmost bits are lost) |

Here are `&`, `|` and `^` for `12` and `10`, worked by hand. Line up the bits, then apply the rule to each column:

```text
      12  =  1 1 0 0
      10  =  1 0 1 0
 12 & 10  =  1 0 0 0  =  8
 12 | 10  =  1 1 1 0  =  14
 12 ^ 10  =  0 1 1 0  =  6
```

For `&`, only the leftmost column has 1 in both, giving `1000` = 8. Python agrees:

```python
>>> 12 & 10, 12 | 10, 12 ^ 10
(8, 14, 6)
```

### Shifts
`x << n` moves every bit `n` places to the left and fills the gap with 0s. Each move left doubles the number, so `x << n` equals `x * 2 ** n`. `x >> n` moves bits right and drops the bits that fall off, so it equals `x // 2 ** n`.

```text
      12  =  1 1 0 0
 12 << 2  =  1 1 0 0 0 0  =  48
 12 >> 2  =  1 1  =  3
```

### Bitwise NOT: `~x = -(x + 1)`
`~` flips every bit. For a number 0 or above, the result is negative, so we need one more idea.

::: definition
**Two's complement** is a way of writing negative integers in binary with a fixed number of bits. With 8 bits, the leftmost bit is worth $-128$ instead of $+128$, so a 1 there makes the number negative.
:::

Python does not store integers this way (it stores a sign and a size), but its bitwise operators act *as if* it did, with as many bits as needed. Here is `~12` with 8 bits:

```text
      12  =  0 0 0 0 1 1 0 0
     ~12  =  1 1 1 1 0 0 1 1  =  -13
```

Read in two's complement, `11110011` is $-128 + 64 + 32 + 16 + 2 + 1 = -13$. Flipping every bit of `x` always gives `-(x + 1)`:

```python
>>> ~12, ~0, ~-5
(-13, -1, 4)
>>> bin(-13)
'-0b1101'
```

`bin()` does not show two's-complement bits. For a negative number it shows a minus sign and the binary of the size: `-0b1101` means $-13$.

::: {.interactive file="bitwise-operators.html"}
Take `a = 13` and `b = 6`. Write both in binary and predict `a & b`, `a | b`, `a ^ b` and `~a`. Then choose each operator on the page and compare one column at a time.
:::

::: {.example title="Switching lab lights with bits"}
A college lab has four lights, D, C, B and A. One number stores them all: each bit is one light (1 = on). The state `0b1010` means D and B are on, C and A are off.

1. **Turn on light A only.** OR with `0b0001`: OR with 1 sets a bit to 1; OR with 0 keeps it.
2. **Test light C.** AND with `0b0100`: all other bits become 0, so the result is non-zero only if C is on.
3. **Toggle (flip) light B.** XOR with `0b0010`: XOR with 1 flips a bit; XOR with 0 keeps it.

```python
>>> state = 0b1010
>>> bin(state | 0b0001)
'0b1011'
>>> state & 0b0100
0
>>> bin(state ^ 0b0010)
'0b1000'
```
:::

::: try
Let `a = 9` and `b = 5`. Step 1: `9` is `1001` and `5` is `0101` in binary. Now find `a & b`, `a | b`, `a ^ b`, `~a`, `a << 1` and `a >> 1`, showing the binary columns.
:::

::: misconception
"`2 ^ 3` means 2 to the power 3, so it is 8." It is tempting because some calculators use `^` for power. In Python, `^` is XOR: `10` XOR `11` is `01`, so `2 ^ 3` is `1`. Power is `**`. Similarly, `&` and `|` work on bits; they are not the words `and` and `or` (3.4).
:::

::: keyidea
Bitwise operators work column by column on the binary form of integers; `x << n` is `x * 2 ** n`, `x >> n` is `x // 2 ** n`, and `~x` is `-(x + 1)`.
:::

::: check
1. Find `6 & 3`, `6 | 3` and `6 ^ 3`, showing the binary columns.
2. Without converting to binary, write the value of `~20`. Explain your rule.
3. Explain why `5 << 3` equals `40`.
:::

## 3.4 The Compound Assignment Operator, Boolean Operator, Relational Operator
A shop offers "free delivery if the bill is at least Rs 1000 *or* the customer is a member". The program must compare numbers, combine the answers, and update the bill as items are added. This topic gives you the tools.

::: definition
A **compound assignment operator** (such as `+=`) does an operation and an assignment in one step: `x += 5` means `x = x + 5`.

A **relational operator** (comparison operator) compares two values and gives a `bool`: `True` or `False`.

A **Boolean operator** (logical operator: `and`, `or`, `not`) combines or reverses true/false values.
:::

In plain words: `+=` updates a variable; comparisons ask yes/no questions; `and`, `or`, `not` join the answers.

### Compound assignment operators
Programs often update a variable from its old value: `total = total + 180`. The short form is `total += 180`. Every binary arithmetic and bitwise operator has one (unary `~` has none). (Unit 2 noted that Python's grammar calls `=`, `+=` and `-=` delimiters; the syllabus and most textbooks call them operators.)

| Operator | Example | Same as |
|---|---|---|
| `+=` | `x += 3` | `x = x + 3` |
| `-=` | `x -= 3` | `x = x - 3` |
| `*=` | `x *= 3` | `x = x * 3` |
| `/=` | `x /= 3` | `x = x / 3` |
| `//=`, `%=`, `**=` | `x //= 3` | `x = x // 3` |
| `&=`, `\|=`, `^=`, `<<=`, `>>=` | `x <<= 1` | `x = x << 1` |

The variable must already exist, or Python gives a **NameError** (a name with no value). There is no `++`: write `count += 1`.

```python
# savings.py - Sita's savings over one week
balance = 500     # starting money in rupees
balance += 200    # gift from her aunt
balance -= 150    # bought a book
balance *= 2      # her father doubles it
balance //= 3     # shares equally with two cousins
print("Balance:", balance)
```

```text
Balance: 366
```

Trace: 500 → 700 → 550 → 1100 → 1100 // 3 = 366.

### Relational operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `5 == 5.0` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `<` | less than | `3 < 2` | `False` |
| `>` | greater than | `3 > 2` | `True` |
| `<=` | less than or equal to | `4 <= 4` | `True` |
| `>=` | greater than or equal to | `40 >= 45` | `False` |

`=` and `==` are different. `=` *stores* a value (`x = 5`). `==` *asks* whether two values are equal (`x == 5`).

An `int` and a `float` compare by value, so `5 == 5.0` is `True`. Very small rounding errors in floats can surprise you, though: `0.1 + 0.2 == 0.3` is `False`, because `0.1 + 0.2` works out to `0.30000000000000004`, a tiny bit more than 0.3.

### Chained comparisons
Python lets you write comparisons in a chain, as in mathematics. `a < b < c` means `a < b and b < c`:

```python
>>> marks = 72
>>> 60 <= marks < 80
True
```

### Comparing strings
::: definition
**Lexicographic order** is dictionary order: two strings are compared character by character, and the first pair of different characters decides.

A character's **code point** is its Unicode number, which `ord()` shows (Unit 2, topic 2.1).
:::

Python compares strings in lexicographic order, using code points:

```python
>>> ord("Z"), ord("a")
(90, 97)
>>> "Zebra" < "apple"
True
>>> "ram" < "ramesh"
True
>>> "10" < "9"
True
```

- `Z` (90) is less than `a` (97): every capital letter comes before every small letter.
- If one string starts the other, the shorter is smaller: `"ram" < "ramesh"`.
- `"10" < "9"`, because `"1"` comes before `"9"`. Convert input with `int()` first.

`"5" == 5` is `False`: text never equals a number. `"5" < 5` is an error, a **TypeError** (an operation used on a type that does not support it): `TypeError: '<' not supported between instances of 'str' and 'int'`.

### Boolean operators: `and`, `or`, `not`

| `A` | `B` | `A and B` | `A or B` | `not A` |
|---|---|---|---|---|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

`and` needs both sides `True`; `or` needs at least one; `not` reverses a value. Precedence: `not`, then `and`, then `or`, all below the comparisons, so `x > 0 and x < 10` needs no brackets.

### Truthiness
::: definition
A value is **falsy** if Python treats it as false in a condition, and **truthy** if Python treats it as true.
:::

The falsy values you know are `False`, `0`, `0.0`, the empty string `""` and `None` (Python's value meaning "nothing"). Every other value you know is truthy. `bool()` shows how a value counts:

```python
>>> bool(0), bool(0.0), bool("")
(False, False, False)
>>> bool(7), bool(" "), bool("0")
(True, True, True)
```

`" "` and `"0"` are not empty, so they are truthy.

### Short-circuit evaluation
::: definition
**Short-circuit evaluation** means Python stops working out a Boolean expression as soon as it knows the answer.
:::

The rules are:

- `A and B`: if `A` is falsy, Python returns `A` and never looks at `B`. Otherwise it returns `B`.
- `A or B`: if `A` is truthy, Python returns `A` and skips `B`. Otherwise it returns `B`.

```mermaid
%% caption: Figure 3.4 — How A and B is evaluated
flowchart LR
  S[Work out A] --> Q{A is falsy?}
  Q -->|Yes| R1[Result is A]
  Q -->|No| R2[Work out B; result is B]
```

So `and` and `or` return one of the operands, not always `True` or `False`:

```python
>>> 0 and 5
0
>>> 3 and 5
5
>>> "" or "Guest"
'Guest'
>>> n = 0
>>> n != 0 and 100 / n > 5
False
```

In the last line, `n != 0` is `False`, so Python never runs `100 / n`: no ZeroDivisionError.

### Two more operators, briefly: `in` and `is`
`in` tests **membership**: `"mo" in "momo"` is `True`. `is` tests **identity**: whether two names refer to the same object in memory; to compare values, use `==`. Both rank with the comparisons.

::: {.example title="Scholarship rule at a college"}
A college in Butwal gives a scholarship if GPA is at least 3.6 **and** family income is below Rs 5,00,000, **or** if the student is a national player. Check Anil: GPA 3.8, income Rs 6,20,000, national player.

1. **Write each condition.** `gpa >= 3.6`, `income < 500000`, `player` (a `bool`).
2. **Join them.** `and` runs before `or`, matching the rule: `gpa >= 3.6 and income < 500000 or player`.
3. **Evaluate.** `True and False` is `False`; then `False or True` is `True`. Anil qualifies as a national player.

```python
>>> gpa, income, player = 3.8, 620000, True
>>> gpa >= 3.6 and income < 500000 or player
True
```
:::

::: try
Let `x = 7`, `y = 0` and `name = ""`. Step 1: `x > 5 and y` → `x > 5` is `True`, so Python returns the right side, `y`, which is `0`. Now find the values of `not y`, `name or "Guest"`, `x % 2 == 1 or x / y > 1`, and `3 < x <= 7`.
:::

::: misconception
"`x =+ 5` adds 5 to `x`." It looks like `+=`, but Python reads it as `x = +5`: it stores 5 and loses the old value, with no error message. Write `+=`, with the `+` first.
:::

::: keyidea
Relational operators give `True` or `False`; `and`, `or` and `not` combine them and stop early when the answer is known; `x += 5` is a short way to write `x = x + 5`.
:::

::: check
1. Explain the difference between `x = 10` and `x == 10`.
2. Why is `"10" < "9"` `True` but `10 < 9` `False`?
3. What does `count != 0 and total / count > 50` give when `count` is `0`? Why is there no error?
:::

## Connections
This unit used Unit 2's types: `/` gives a `float`, `+` and `*` act differently on `str`, and `input()` returns a `str` to convert before arithmetic. Test operators in interactive mode (Unit 1).

In Unit 4 (Control Statements), every `if` and `while` needs a condition built from relational and Boolean operators, and `+=` updates counters in loops. In industry, bitwise operators pack many on/off flags into one number, in networking and device code.

## Summary
- An operator acts on operands.
- `/` always gives a `float`; `//` rounds down, so `-7 // 2` is `-4`; `%` gives the remainder, with the divisor's sign.
- Precedence, highest first: brackets, `**`, unary, `* / // %`, `+ -`, shifts, `&`, `^`, `|`, comparisons, `not`, `and`, `or`.
- Most operators are left-to-right; `**` is right-to-left, so `2 ** 3 ** 2` is `512`, and `-2 ** 2` is `-4`.
- Bitwise operators work on binary digits; `x << n` is `x * 2 ** n`, `x >> n` is `x // 2 ** n`, and `~x` is `-(x + 1)`.
- `x += 5` means `x = x + 5`.
- Relational operators give `True` or `False`, can be chained, and compare strings by code point.
- `and` and `or` short-circuit and return an operand; `0`, `0.0`, `""`, `None` and `False` are falsy.

## Key terms
| Term | Meaning |
|---|---|
| Operator | a symbol for an operation, such as `+` |
| Operand | a value an operator works on |
| Binary / unary operator | an operator with two operands / one operand |
| Floor division (`//`) | division rounded down to a whole number |
| Modulo (`%`) | the remainder after floor division |
| Operator precedence | the rule for which operator is done first |
| Associativity | the order for operators of equal precedence |
| Bit | a single binary digit, 0 or 1 |
| Bitwise operator | an operator that works on integers bit by bit |
| Two's complement | a way of writing negative integers in binary; Python's bitwise operators act as if it were used, so `~x` equals `-(x + 1)` |
| Compound assignment | an operator such as `+=` that operates and assigns in one step |
| Relational operator | compares two values and gives `True` or `False` |
| Lexicographic order, code point | dictionary order; a character's Unicode number (`ord()`) |
| Concatenation | joining strings with `+` |
| Boolean operator | `and`, `or`, `not` |
| Truthy / falsy | counts as true / false in a condition |
| Short-circuit evaluation | stopping as soon as the result is known |
| ZeroDivisionError, TypeError, NameError | errors for dividing by zero, a wrong type, a name with no value |

## Practice questions

### Short answer
**Q1.** What is an operator? Differentiate between an operator and an operand with an example. *[2 marks · Remember]*

**Q2.** Write the output of `print(17 // 5, 17 % 5, 17 / 5)`. *[2 marks · Apply]*

**Q3.** Differentiate between `=` and `==` in Python. *[2 marks · Understand]* *(links Unit 2)*

**Q4.** Find the values of `-7 // 2` and `-7 % 2`. Justify your answer. *[2 marks · Apply]*

**Q5.** Why does `2 ** 3 ** 2` give `512` and not `64`? *[2 marks · Understand]*

**Q6.** Find the values of `~12` and `12 >> 2`. *[2 marks · Apply]*

**Q7.** What is short-circuit evaluation? Give one example. *[2 marks · Remember]*

### Medium answer
**Q8.** Explain the arithmetic operators of Python with an example of each. *[5 marks · Understand]*

**Q9.** Define operator precedence and associativity. Evaluate `5 + 2 * 3 ** 2 // 4 % 5 - 1` step by step. *[5 marks · Apply]*

**Q10.** Explain the bitwise operators of Python, taking `a = 6` and `b = 3`. Show the binary working for each. *[5 marks · Apply]*

**Q11.** Write a program that reads an amount in rupees (a whole number) and prints how many Rs 100 notes, Rs 10 notes and Rs 1 coins make that amount, using the fewest notes. Show the output for 1234. *[5 marks · Apply]* *(links Unit 2)*

### Long answer
**Q12.** Explain relational and Boolean operators with examples, including chained comparisons, string comparison, truthiness and short-circuit evaluation. *[10 marks · Understand]*

**Q13.** Explain operator precedence and associativity in Python with a table. Then evaluate each expression step by step: (a) `-3 ** 2 + 18 / 3 * 2` (b) `4 > 2 and 3 + 2 == 5 or not True` (c) `7 & 3 | 8 ^ 2`. *[10 marks · Analyse]*

### Application
**Q14.** A student's billing program for a momo shop in Pokhara has four operator mistakes. Explain what Python actually does on each line and correct it. *[10 marks · Evaluate]* *(links Unit 2)*

```python
plates = input("Plates: ")
total = plates * 180
count =+ 1
average = 100 + 200 + 300 / 3
discount = 2 ^ 3
```

Intended: (a) line 2, the bill at Rs 180 per plate; (b) line 3, add 1 to `count`, which holds 4; (c) line 4, the average of three bills; (d) line 5, 2 to the power 3.

## Answers

### Before you start
1. `25` is `int`; `25.0` is `float`; `"25"` is `str`; `True` is `bool`.
2. `age` is a `str` (`"18"`), because `input()` always returns a string. Use `age = int(input("Age: "))` to get the number 18.
3. Write `print(24 * 7)`. Script mode does not show the value of an expression automatically.

### 3.1 Arithmetic Operators
1. `5 3 5.75`. (23 ÷ 4 = 5.75; floor is 5; $5 \times 4 = 20$, remainder 3.)
2. The exact value is `-9 / 4` = `-2.25`. Floor division rounds *down*, to the whole number below or equal to `-2.25`, which is `-3`. `-2` is above `-2.25`. Check: $(-3) \times 4 + 3 = -9$, so `-9 % 4` is `3`.
3. `input()` returns a `str`, so `price` is `"90"`. `*` on a string repeats it, giving `"9090"`. Fix: `price = int(input("Price: "))`; then `price * 2` is `180`.

**Your turn:** `125 // 60` = `2` minutes, and `125 % 60` = `5` seconds. So 3725 seconds is 1 hour, 2 minutes and 5 seconds. Check: $3600 + 2 \times 60 + 5 = 3725$.

### 3.2 Operator Precedence and Associativity
1. `2 ** 2` = `4` (highest). Then `%` and `*` (same level) left to right: `4 % 3` = `1`, then `1 * 4` = `4`. Last, `10 - 4` = `6`.
2. `**` has higher precedence than the unary minus on its left, so `-3 ** 2` means `-(3 ** 2)` = `-9`. Write `(-3) ** 2` to get `9`.
3. Python gives `20.0`. `/` and `*` have the same precedence and go left to right: `100 / 10` = `10.0`, then `10.0 * 2` = `20.0`. To get `5.0`, write `100 / (10 * 2)`.

**Your turn:** `20 - 6 // 4 * 3 + 2`. Level 4, left to right: `6 // 4` = `1`, then `1 * 3` = `3`, giving `20 - 3 + 2`. Level 5, left to right: `20 - 3` = `17`, then `17 + 2` = `19`. The answer is `19`.

### 3.3 Bitwise Operator
1. `6` = `110`, `3` = `011`. AND: `010` = `2`. OR: `111` = `7`. XOR: `101` = `5`.
2. `~20` = `-21`, by the rule `~x = -(x + 1)`.
3. `<< 3` moves every bit 3 places left, and each place doubles the number: $5 \times 2^3 = 5 \times 8 = 40$. In binary, `101` becomes `101000`, which is 32 + 8 = 40.

**Your turn:** `9` = `1001`, `5` = `0101`. `a & b` = `0001` = `1`. `a | b` = `1101` = `13`. `a ^ b` = `1100` = `12`. `~a` = `-(9 + 1)` = `-10`. `a << 1` = `10010` = `18`. `a >> 1` = `100` = `4`.

### 3.4 The Compound Assignment Operator, Boolean Operator, Relational Operator
1. `x = 10` is an assignment: it stores 10 in `x`. `x == 10` is a comparison: it asks whether `x` equals 10 and gives `True` or `False`; it does not change `x`.
2. `"10"` and `"9"` are strings, compared character by character: `"1"` (code point 49) is less than `"9"` (57), so the result is `True`. `10` and `9` are numbers, compared by value, and 10 is not less than 9.
3. It gives `False`. `count != 0` is `False`, so `and` short-circuits: Python returns `False` without working out `total / count`. The division by zero never happens.

**Your turn:** `not y` is `True` (0 is falsy). `name or "Guest"` is `'Guest'` (the empty string is falsy, so `or` returns the right side). `x % 2 == 1 or x / y > 1` is `True`: `7 % 2` is `1`, so the left side is `True`, and `or` never works out `x / y`, so there is no ZeroDivisionError. `3 < x <= 7` is `True` (`3 < 7` and `7 <= 7`).

### Practice questions
**Q1.** An operator is a symbol that tells Python to do an operation, such as `+` or `*`. An operand is a value that the operator works on. In `7 + 2`, `+` is the operator and `7` and `2` are the operands.

**Q2.** `3 2 3.4`. `17 // 5` is floor division (3); `17 % 5` is the remainder (2); `17 / 5` is true division and always gives a float (3.4).

**Q3.** `=` is the assignment operator: `x = 5` stores the value 5 in the variable `x`. `==` is a relational operator: `x == 5` checks whether `x` equals 5 and gives `True` or `False` without changing `x`.

**Q4.** `-7 // 2` = `-4`, because the exact value is `-3.5` and `//` rounds down to the next whole number below, `-4`. `-7 % 2` = `1`, because $(-4) \times 2 + 1 = -7$.

**Q5.** `**` is right-associative: it is worked out from right to left. So `2 ** 3 ** 2` = `2 ** (3 ** 2)` = `2 ** 9` = `512`. The value 64 would come from `(2 ** 3) ** 2`.

**Q6.** `~12` = `-(12 + 1)` = `-13`. `12` is `1100` in binary; shifting right by 2 gives `11`, which is `3` (the same as `12 // 2 ** 2`).

**Q7.** Short-circuit evaluation means Python stops evaluating `and`/`or` as soon as the result is known. Example: in `n != 0 and 100 / n > 5` with `n = 0`, the left side is `False`, so Python never does `100 / n` and no error occurs.

**Q8.** Marking points:

- Definition of arithmetic operators (operator and operands) (1)
- `+`, `-`, `*` with examples (1)
- `/` gives a float; `//` rounds down, with an example (1)
- `%` gives the remainder, with an example and the rule `(a // b) * b + a % b == a` (1)
- `**` with an example; the result type rules (int/float) (1)

Model answer: Arithmetic operators do mathematical calculations on numbers. An operator is the symbol; the operands are the values it works on. Python has seven.

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | addition | `17 + 5` | `22` |
| `-` | subtraction | `17 - 5` | `12` |
| `*` | multiplication | `17 * 5` | `85` |
| `/` | true division | `17 / 5` | `3.4` |
| `//` | floor division | `17 // 5` | `3` |
| `%` | modulo | `17 % 5` | `2` |
| `**` | exponent | `2 ** 10` | `1024` |

True division `/` always gives a float, even for `10 / 2`, which is `5.0`. Floor division `//` divides and rounds down to the nearest whole number below or equal, so `-7 // 2` is `-4`. Modulo `%` gives the remainder after floor division; `(a // b) * b + a % b` always equals `a`, for example $3 \times 5 + 2 = 17$. `**` raises a number to a power. With two `int` operands, all operators except `/` give an `int` (except `**` with a negative power: `2 ** -1` is `0.5`); if either operand is a `float`, the result is a `float`. Dividing by zero with `/`, `//` or `%` gives a ZeroDivisionError.

**Q9.** Marking points:

- Precedence defined: which operator is done first (1)
- Associativity defined: order for equal precedence; most left-to-right, `**` right-to-left (1)
- `3 ** 2` = 9 first (1)
- `2 * 9` = 18, `18 // 4` = 4, `4 % 5` = 4, left to right (1)
- `5 + 4` = 9, `9 - 1` = 8; final answer 8 (1)

Model answer: Operator precedence is the rule that decides which operator is done first when an expression contains different operators; higher precedence goes first. For example, `*` is done before `+`. Associativity decides the order when operators have the same precedence. Most operators are left-to-right, so `20 - 5 - 3` is `12`. The power operator `**` is right-to-left, so `2 ** 3 ** 2` is `512`.

Evaluation of `5 + 2 * 3 ** 2 // 4 % 5 - 1`:

1. `**` has the highest precedence: `3 ** 2` = `9`, giving `5 + 2 * 9 // 4 % 5 - 1`.
2. `*`, `//`, `%` share one level and go left to right: `2 * 9` = `18`; `18 // 4` = `4`; `4 % 5` = `4`. Now `5 + 4 - 1`.
3. `+` and `-` go left to right: `5 + 4` = `9`, then `9 - 1` = `8`.

The value is `8`.

**Q10.** Marking points:

- Binary forms: 6 = `110`, 3 = `011` (1)
- `&` = `010` = 2 and `|` = `111` = 7, with the rules (1)
- `^` = `101` = 5, with the rule (1)
- `~6` = `-7` using `~x = -(x + 1)` (1)
- `6 << 1` = `1100` = 12, `6 >> 1` = `11` = 3, with the meaning of shifts (1)

Model answer: Bitwise operators work on the binary form of integers, one bit position at a time. Here 6 is `110` and 3 is `011`.

```text
      6  =  1 1 0
      3  =  0 1 1
  6 & 3  =  0 1 0  =  2
  6 | 3  =  1 1 1  =  7
  6 ^ 3  =  1 0 1  =  5
```

- AND `&` gives 1 only where both bits are 1: `6 & 3` = `2`.
- OR `|` gives 1 where at least one bit is 1: `6 | 3` = `7`.
- XOR `^` gives 1 where the bits are different: `6 ^ 3` = `5`.
- NOT `~` flips every bit. With 8 bits, `00000110` becomes `11111001`, which in two's complement is $-128 + 64 + 32 + 16 + 8 + 1 = -7$. Python's bitwise operators act as if numbers were in two's complement, so `~x` = `-(x + 1)` and `~6` = `-7`.
- Left shift `<<` moves bits left and adds 0s: `6 << 1` = `1100` = `12` (the same as $6 \times 2$).
- Right shift `>>` moves bits right and drops the last bit: `6 >> 1` = `11` = `3` (the same as `6 // 2`).

**Q11.** Marking points:

- Reading input and converting with `int()` (1)
- Hundreds with `// 100` (1)
- Tens from the remainder: `% 100 // 10` (1)
- Ones with `% 10` (1)
- Correct output for 1234 (1)

Model answer: `input()` returns a string, so the amount is converted with `int()`. Floor division by 100 gives the number of Rs 100 notes. The remainder after hundreds, `amount % 100`, is shared out into Rs 10 notes with `// 10`. Whatever is left, `amount % 10`, is paid in Rs 1 coins.

```python
# notes.py - fewest notes and coins for an amount
amount = int(input("Amount in rupees: "))
hundreds = amount // 100         # Rs 100 notes
tens = amount % 100 // 10        # Rs 10 notes from what is left
ones = amount % 10               # Rs 1 coins
print("Rs 100 notes:", hundreds)
print("Rs 10 notes:", tens)
print("Rs 1 coins:", ones)
```

```text
Amount in rupees: 1234
Rs 100 notes: 12
Rs 10 notes: 3
Rs 1 coins: 4
```

In `amount % 100 // 10`, `%` and `//` have the same precedence and go left to right: `1234 % 100` = `34`, then `34 // 10` = `3`. Check: $12 \times 100 + 3 \times 10 + 4 = 1234$.

**Q12.** Marking points:

- Relational operators: all six, giving `True`/`False`, with examples; `=` versus `==` (2)
- Chained comparisons: `a < b < c` means `a < b and b < c`, with example (1)
- String comparison: character by character by code point; capitals before small letters; `"10" < "9"` (2)
- Boolean operators `and`, `or`, `not` with truth table and precedence (2)
- Truthiness: falsy values listed, `bool()` (1)
- Short-circuit: rule for `and` and `or`, returns an operand, use to avoid division by zero (2)

Model answer: *Relational operators* compare two values and give a `bool`. Python has six: `==` (equal), `!=` (not equal), `<`, `>`, `<=` and `>=`. For example, `5 != 3` is `True` and `40 >= 45` is `False`. An `int` and a `float` compare by value, so `5 == 5.0` is `True`. `==` must not be confused with `=`: `=` stores a value, `==` only asks a question.

*Chained comparisons.* Comparisons can be chained as in mathematics. `60 <= marks < 80` means `60 <= marks and marks < 80`; with `marks = 72` it gives `True`.

*Comparing strings.* Strings are compared character by character in dictionary (lexicographic) order, using each character's code point, which `ord()` shows. The first different pair of characters decides. `"apple" < "banana"` is `True`. `"Zebra" < "apple"` is also `True`, because `ord("Z")` is 90 and `ord("a")` is 97, so capitals come before small letters. A shorter string that starts the other is smaller: `"ram" < "ramesh"`. Digits in strings are not numbers: `"10" < "9"` is `True`, because `"1"` comes before `"9"`. Comparing a string with a number using `<` gives a TypeError.

*Boolean operators.* `and` is `True` only when both sides are true; `or` is `True` when at least one side is true; `not` reverses a value.

| `A` | `B` | `A and B` | `A or B` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

`not True` is `False`. Their precedence is `not`, then `and`, then `or`, all below the comparisons, so `x > 0 and x < 10` needs no brackets.

*Truthiness.* Any value can act as true or false. The falsy values are `False`, `0`, `0.0`, the empty string `""` and `None`; all other values are truthy. `bool("")` is `False`, but `bool("0")` is `True`, because `"0"` is not empty.

*Short-circuit evaluation.* Python stops as soon as the answer is known. In `A and B`, if `A` is falsy, Python returns `A` without looking at `B`; otherwise it returns `B`. In `A or B`, if `A` is truthy, Python returns `A`; otherwise it returns `B`. So `3 and 5` gives `5`, and `"" or "Guest"` gives `'Guest'`. This is useful for safety: with `n = 0`, `n != 0 and 100 / n > 5` gives `False`, and the division by zero never runs.

**Q13.** Marking points:

- Definitions of precedence and associativity (2)
- Precedence table in the correct order, with associativity, `**` right-to-left (3)
- (a) correct steps and answer `3.0` (2)
- (b) correct steps and answer `True` (1.5)
- (c) correct steps and answer `11` (1.5)

Model answer: Operator precedence is the rule that decides which operator is done first in an expression with different operators. Associativity decides the order for operators of the same precedence: left-to-right for most, right-to-left for `**`.

| Level | Operators | Associativity |
|---|---|---|
| 1 (highest) | `( )` | (inside first) |
| 2 | `**` | right-to-left |
| 3 | unary `+x`, `-x`, `~x` | right-to-left |
| 4 | `*`, `/`, `//`, `%` | left-to-right |
| 5 | `+`, `-` | left-to-right |
| 6 | `<<`, `>>` | left-to-right |
| 7 | `&` | left-to-right |
| 8 | `^` | left-to-right |
| 9 | `\|` | left-to-right |
| 10 | `==`, `!=`, `<`, `>`, `<=`, `>=`, `in`, `not in`, `is`, `is not` | chained |
| 11 | `not` | right-to-left |
| 12 | `and` | left-to-right |
| 13 (lowest) | `or` | left-to-right |

(a) `-3 ** 2 + 18 / 3 * 2`

1. `**` first, and it is above the unary minus on its left: `-(3 ** 2)` = `-9`.
2. `/` and `*` left to right: `18 / 3` = `6.0`; `6.0 * 2` = `12.0`.
3. `-9 + 12.0` = `3.0` (a float, because `/` gave a float).

(b) `4 > 2 and 3 + 2 == 5 or not True`

1. Arithmetic first: `3 + 2` = `5`.
2. Comparisons: `4 > 2` is `True`; `5 == 5` is `True`.
3. `not True` is `False`.
4. `and` before `or`: `True and True` is `True`; then `True or False` is `True`.

(c) `7 & 3 | 8 ^ 2`

1. `&` is highest of the three: `7 & 3` → `111 & 011` = `011` = `3`.
2. `^` next: `8 ^ 2` → `1000 ^ 0010` = `1010` = `10`.
3. `|` last: `3 | 10` → `0011 | 1010` = `1011` = `11`.

**Q14.** Marking points:

- (a) `input()` returns `str`; `"3" * 180` repeats the text; fix with `int(input(...))` (3)
- (b) `=+ 1` is `= +1`, so `count` becomes 1, not 5; fix `count += 1` (2)
- (c) `/` before `+`, so the result is `400.0`, not 200; fix with brackets (3)
- (d) `^` is XOR, `2 ^ 3` is `1`; fix `2 ** 3` = 8 (2)

Model answer: (a) `input()` always returns a string (Unit 2). If the user types 3, `plates` is `"3"`, and `*` on a string repeats it, so `total` becomes the digit 3 written 180 times, not a number. Python gives no error, which makes the mistake hard to see. The fix is `plates = int(input("Plates: "))`; then 3 plates give `total` = `540`.

(b) Python reads `count =+ 1` as `count = +1`: an ordinary assignment of the number plus one. So `count` becomes `1`, and its old value 4 is lost, again with no error. The intended operator is the compound assignment `+=`: `count += 1`, which means `count = count + 1` and gives `5`.

(c) `/` has higher precedence than `+`, so Python works out `300 / 3` = `100.0` first and then adds: `100 + 200 + 100.0` = `400.0`. This is not the average. Brackets have the highest precedence, so the fix is `average = (100 + 200 + 300) / 3`, which gives `200.0`.

(d) In Python `^` is the bitwise XOR operator, not power. `2` is `10` and `3` is `11` in binary; XOR gives `01`, so `discount` is `1`. The power operator is `**`: `discount = 2 ** 3` gives `8`.

In each case the program runs without an error message but gives a wrong value, so the programmer must know the operator rules, and should test each line in interactive mode.

## Further reading
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapter on numbers, including numeric operators, bit operators and operator precedence.
- Allen Downey, *Think Python* (Green Tea Press): the chapter on variables, expressions and statements (operators and order of operations), and the chapter on conditionals (floor division and modulus, Boolean expressions, logical operators).
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapter on data and expressions (arithmetic expressions and precedence) and the section on Boolean expressions in the chapter on control statements.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapter on operators and expressions.
- The official Python Tutorial at docs.python.org, section "Using Python as a Calculator", and the Language Reference, section "Expressions" → "Operator precedence".
