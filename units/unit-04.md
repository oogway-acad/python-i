# Unit 4: Control Statements

## Learning objectives
By the end of this unit you will be able to:

1. Write `if`, `if-else`, `if-elif-else` and nested `if` statements with correct indentation to make decisions in a program. *(Apply)*
2. Write `while` loops for counting, sentinel input and input validation, and stop an infinite loop. *(Apply)*
3. Use `for` loops with `range()` (start, stop, step, including negative steps) and with strings, and use nested loops to print patterns. *(Apply)*
4. Trace a loop with a trace table and predict its exact output. *(Analyse)*
5. Explain what `break`, `continue`, `pass`, `assert` and `return` do, and choose the right one for a situation. *(Understand, Evaluate)*
6. Create complete programs for classic problems: even/odd, largest of three, grades, leap year, sum of digits, factorial, Fibonacci, prime check and multiplication table. *(Create)*

## Before you start
This unit uses ideas from Units 1, 2 and 3:

- Indentation: Python uses spaces at the start of a line to group code (Unit 1, topic 1.6).
- `input()` always gives text, so you convert it with `int()`; `print()` shows values (Unit 2).
- Arithmetic operators, especially `%` (remainder) and `//` (floor division), and compound assignment such as `total += 5` (Unit 3).
- Relational operators (`==`, `!=`, `<`, `>`, `<=`, `>=`) and Boolean operators (`and`, `or`, `not`) give `True` or `False` (Unit 3).

::: check
1. What are the values of `17 % 5` and `17 // 5`? (Unit 3)
2. What is the value of `5 > 3 and 2 > 4`? Explain. (Unit 3)
3. `x = input("Age: ")` and the user types `20`. What is the type of `x`, and how do you get the number 20 from it? (Unit 2)
:::

## The big picture
A college in Butwal has 500 students. For each student, a program must read the marks, decide the grade, and print a result line. So far, your programs run every line once, from top to bottom. That is not enough here. The program must **choose** (which grade?) and **repeat** (500 times).

The order in which a program's statements run is called its **flow of control**. This unit teaches the statements that change that order: decisions (`if`), loops (`while`, `for`) and jumps (`break`, `continue`, `return`). With them, ten lines of code can handle 500 students, or 5 million.

```mermaid
%% caption: Figure 4.1 — Concept map of Unit 4
mindmap
  root((Control statements))
    Decisions
      if
      if-else
      if-elif-else
      nested if
    Loops
      while
      for and range
      nested loops
    Jumps and checks
      break
      continue
      pass
      assert
      return
```

## 4.1 Decision making statement-if-else, if-elif-else
A bus in Kathmandu charges Rs 30, but students with an ID card pay half. A fare program must look at each passenger and **choose** one of two prices. How do we tell Python to choose?

::: definition
A **control statement** is a statement that changes the normal top-to-bottom order in which a program runs.

A **condition** is an expression whose value is `True` or `False`, such as `marks >= 40`.

A **decision-making statement** (also called a **selection statement**) runs a block of code only if a condition is `True`. Python's decision-making statements are `if`, `if-else` and `if-elif-else`.

A **block** (or **suite**) is a group of statements that belong together. In Python, a block is the set of lines indented under a line that ends with a colon `:`.
:::

In plain words: a decision-making statement is a fork in the road. Python checks a condition and takes one path.

### Indentation and blocks
**Indentation** means the spaces at the start of a line. In Python, indentation is part of the grammar. Every line in a block must have the same indentation. The standard is **4 spaces** per level. IDLE and VS Code add them for you after a colon.

Two rules:

1. A line that starts a block (`if`, `else`, `while`, `for`, `def`...) ends with a colon `:`.
2. The lines inside the block are indented. The first line that is *not* indented ends the block.

If you forget to indent, Python refuses to run the program:

```python
# vote.py - the print line is not indented
age = 20
if age >= 18:
print("You can vote.")
```

```text
  File "vote.py", line 4
    print("You can vote.")
    ^
IndentationError: expected an indented block after 'if' statement on line 3
```

An **IndentationError** is a kind of SyntaxError: the code breaks Python's grammar rules, so no line runs. (Read the last line of an error first; other lines may differ between Python versions.)

### The plain if statement
The simplest decision: do something only when a condition is true.

```text
if condition:
    statements      # run only when condition is True
```

```mermaid
%% caption: Figure 4.2 — Flowchart of an if statement
flowchart TD
  A[Start] --> B{Condition True?}
  B -->|Yes| C[Run the if block]
  B -->|No| D[Next statement]
  C --> D
```

A momo restaurant gives 10% off bills above Rs 1000:

```python
# discount.py - a plain if statement
bill = 1250
if bill > 1000:
    print("Congratulations! You get 10% off.")
    bill = bill - bill // 10
print("Amount to pay: Rs", bill)
```

```text
Congratulations! You get 10% off.
Amount to pay: Rs 1125
```

`bill // 10` is one tenth of the bill (10%), in whole rupees. The last `print` is not indented, so it is outside the block and always runs. With `bill = 800`, the condition is `False`, the block is skipped, and the output is only `Amount to pay: Rs 800`.

### The if-else statement
Often you need one action when the condition is true and a different action when it is false.

```text
if condition:
    statements_A    # when condition is True
else:
    statements_B    # when condition is False
```

```mermaid
%% caption: Figure 4.3 — Flowchart of if-else
flowchart TD
  A{Condition True?} -->|Yes| B[Block A]
  A -->|No| C[Block B]
  B --> D[Next statement]
  C --> D
```

Exactly one of the two blocks runs, never both, never neither. The classic example is even or odd. A number is **even** if dividing by 2 leaves remainder 0, so we test `n % 2 == 0`.

```python
# even_odd.py - is a number even or odd?
n = int(input("Enter a whole number: "))
if n % 2 == 0:
    print(n, "is even.")
else:
    print(n, "is odd.")
```

Sample runs (what you type is shown after the colon):

```text
Enter a whole number: 17
17 is odd.

Enter a whole number: 24
24 is even.
```

Note the two different signs: `=` **assigns** a value (`n = 5`), while `==` **compares** two values (`n == 5`). Writing `if n % 2 = 0:` gives `SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?`

### The if-elif-else ladder
Grades need more than two choices. `elif` means "else if". An **if-elif-else ladder** checks conditions from top to bottom and runs the block of the **first** true condition only. The `else` at the end catches every other case. (The syllabus writes "if-elseif-else"; in Python the keyword is `elif`.)

```text
if condition1:
    block1
elif condition2:
    block2
elif condition3:
    block3
else:
    block4          # when no condition is True
```

```mermaid
%% caption: Figure 4.4 — An if-elif-else ladder for grades
flowchart TD
  A{"marks >= 80?"} -->|Yes| GA[Grade A]
  A -->|No| B{"marks >= 65?"}
  B -->|Yes| GB[Grade B]
  B -->|No| C{"marks >= 50?"}
  C -->|Yes| GC[Grade C]
  C -->|No| D{"marks >= 40?"}
  D -->|Yes| GD[Grade D]
  D -->|No| GF[Grade F]
```

::: {.example title="Grade calculator with an if-elif-else ladder"}
A teacher uses this example scale: 80 and above A, 65–79 B, 50–64 C, 40–49 D, below 40 F. Write a program that reads marks and prints the grade.

1. **Read the input.** `input()` gives text, so convert it with `int()`.
2. **Order the conditions from highest to lowest.** When Python reaches `elif marks >= 65`, it already knows `marks >= 80` was false. So this line really means "65 to 79". We do not need to write `marks < 80`.
3. **Use `else` for the last case.** Anything below 40 is F, so no condition is needed.
4. **Print once, after the ladder.** Each branch only stores the grade in `grade`; one `print` at the end shows it.

```python
# grade.py - grade from marks (example scale)
marks = int(input("Enter marks (0-100): "))
if marks >= 80:
    grade = "A"
elif marks >= 65:
    grade = "B"
elif marks >= 50:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)
```

```text
Enter marks (0-100): 72
Grade: B

Enter marks (0-100): 35
Grade: F
```

5. **Trace 72.** `72 >= 80` is False, so go on. `72 >= 65` is True, so `grade = "B"`. Python skips all the remaining tests.
:::

### Nested if
A **nested if** is an `if` statement inside another `if` (or `else`) block. Use it when a second question only makes sense after the first answer. To find the largest of three numbers: first compare `a` and `b`; then compare the winner with `c`.

```python
# largest.py - largest of three numbers (nested if)
a = int(input("First number: "))
b = int(input("Second number: "))
c = int(input("Third number: "))
if a >= b:
    if a >= c:
        largest = a
    else:
        largest = c
else:
    if b >= c:
        largest = b
    else:
        largest = c
print("Largest:", largest)
```

```text
First number: 12
Second number: 45
Third number: 30
Largest: 45
```

The inner `if` is indented 4 more spaces, so it belongs to the outer block. With `and`, the same logic is a flat ladder, which is often easier to read:

```python
# largest2.py - largest of three with and
a = 12
b = 45
c = 30
if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c
print("Largest:", largest)
```

```text
Largest: 45
```

::: {.example title="Leap year"}
In the Gregorian (AD) calendar, a year is a **leap year** (366 days) if it is divisible by 4, except century years (divisible by 100), which are leap years only if divisible by 400. So 2024 is a leap year, 1900 is not, and 2000 is.

1. **Test the most special case first.** Divisible by 400: always a leap year.
2. **Then the exception.** Divisible by 100 (but not 400, or step 1 would have caught it): not a leap year.
3. **Then the normal rule.** Divisible by 4: a leap year.
4. **Everything else** is not a leap year. "Divisible by k" means `year % k == 0`.

```python
# leap.py - is a year a leap year?
year = int(input("Enter a year: "))
if year % 400 == 0:
    print(year, "is a leap year.")
elif year % 100 == 0:
    print(year, "is not a leap year.")
elif year % 4 == 0:
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")
```

```text
Enter a year: 2024
2024 is a leap year.

Enter a year: 1900
1900 is not a leap year.

Enter a year: 2000
2000 is a leap year.
```

5. **One-line condition.** With Boolean operators (Unit 3), the whole rule is `(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`. Both versions give the same answers.
:::

### The conditional expression
For a simple two-way choice of a **value**, Python has a one-line form called the **conditional expression** (or ternary operator): `value1 if condition else value2`. It gives `value1` when the condition is true, otherwise `value2`.

```python
>>> age = 16
>>> status = "adult" if age >= 18 else "minor"
>>> status
'minor'
```

Use it only for short choices. For anything with several statements, write a normal `if-else`.

::: try
A cinema in Pokhara charges Rs 200 for children under 12, Rs 250 for people aged 60 or more, and Rs 400 for everyone else. Step 1: read the age with `age = int(input("Enter age: "))`. Step 2: the first test is `if age < 12:` with `price = 200`. Now complete the ladder, print `Ticket price: Rs` followed by the price, and give the output when the age is 65.
:::

| Criterion | `if` | `if-else` | `if-elif-else` | nested `if` |
|---|---|---|---|---|
| Number of paths | 1 (run or skip) | 2 | 3 or more | depends on depth |
| Blocks that run | 0 or 1 | exactly 1 | exactly 1 (if `else` present) | 0 or more, one per level |
| Typical use | optional extra action | yes/no choice | grade, slab, menu | a question that depends on an earlier answer |
| Example | discount over Rs 1000 | even or odd | grade calculator | largest of three |

::: misconception
"In an elif ladder, the order of the conditions does not matter." It is tempting because each condition looks complete. But Python stops at the **first** true condition. If you put `if marks >= 40:` first, a student with 92 gets D, because `92 >= 40` is already true and the `>= 80` test is never reached. Put the strictest condition first.
:::

::: misconception
"Several `if` statements are the same as one `if-elif` ladder." They are not. Separate `if` statements are **all** checked:

```python
# two_ifs.py - separate ifs: both can run
marks = 92
if marks >= 80:
    print("A")
if marks >= 65:
    print("B")
```

```text
A
B
```

With `elif` in place of the second `if`, only `A` is printed. Use `elif` when the choices exclude each other.
:::

::: keyidea
An `if` statement runs an indented block only when its condition is `True`; in an `if-elif-else` ladder, exactly one block runs: the first one whose condition is true, or the `else`.
:::

::: check
1. What does this print, and why not more?

```python
x = 7
if x > 5:
    print("A")
elif x > 3:
    print("B")
else:
    print("C")
```

2. Explain why `if n % 2 = 0:` fails, and correct it.
3. Rewrite the largest-of-three program for four numbers `a`, `b`, `c`, `d` using `and` in a ladder. Which version, nested or `and`, would you choose, and why?
:::

## 4.2 Loop Control Statements- while loop, for loop
Write a program that prints the multiplication table of 7. You could write ten `print` lines. Now print the tables of 1 to 20: 200 lines! A loop does the same work in three lines.

::: definition
A **loop** (or **iteration statement**) is a statement that repeats a block of code. Python has two loops: `while` and `for`.

One run of the loop body is called an **iteration**.

The **loop body** is the indented block that is repeated.

A **loop variable** (or **counter**) is a variable whose value changes on each iteration and usually controls when the loop stops.
:::

In plain words: a loop is an instruction like "keep stirring until the dal is thick" (`while`) or "for each of the 30 students, take attendance" (`for`).

### The while loop
A **`while` loop** repeats its body as long as its condition is `True`. Python checks the condition **before** every iteration. When it becomes `False`, the loop ends and the program continues after the body.

```text
while condition:
    statements      # repeated while condition is True
```

```mermaid
%% caption: Figure 4.5 — Flowchart of a while loop
flowchart TD
  A[Set up variables] --> B{Condition True?}
  B -->|Yes| C[Run loop body]
  C --> D[Update loop variable]
  D --> B
  B -->|No| E[Statement after loop]
```

A counting loop has three parts: **start** the counter, **test** it, **update** it.

```python
# count.py - print 1 to 5 with a while loop
count = 1              # start
while count <= 5:      # test
    print(count)
    count += 1         # update
print("Done")
```

```text
1
2
3
4
5
Done
```

When `count` becomes 6, `6 <= 5` is False and the loop ends. The body ran 5 times.

### Trace tables
A **trace table** is a table that records the value of each variable after each step of a program. You "run" the code by hand, one row per iteration. Examiners often ask for one, and it is the best way to find bugs in loops.

```python
# sum_n.py - add 1 + 2 + ... + n
n = 4
total = 0
i = 1
while i <= n:
    total += i
    i += 1
print("Sum =", total)
```

```text
Sum = 10
```

| Iteration | i at start | i <= 4? | total after | i after |
|---|---|---|---|---|
| 1 | 1 | True | 1 | 2 |
| 2 | 2 | True | 3 | 3 |
| 3 | 3 | True | 6 | 4 |
| 4 | 4 | True | 10 | 5 |
| end | 5 | False | 10 | 5 |

The last row is the test that fails. The body does not run, and `Sum = 10` is printed.

::: {.interactive file="loop-tracer.html"}
In `sum_n.py`, suppose `i += 1` comes before `total += i`. Predict the new trace table and the number that is printed. Then swap the two lines on the page, press "Use this code" and step through it. The page also has the `for` loops of this topic and the `break` and `continue` programs of 4.3.
:::

::: {.example title="Sum of digits, with a trace table"}
Find the sum of the digits of 4725 (4 + 7 + 2 + 5 = 18) for any positive number.

1. **Get the last digit.** `num % 10` is the remainder after dividing by 10, which is the last digit: `4725 % 10` is `5`.
2. **Remove the last digit.** `num // 10` drops it: `4725 // 10` is `472`.
3. **Repeat while digits are left.** When `num` becomes 0, no digits remain. We do not know in advance how many digits there are, so a `while` loop fits.

```python
# digit_sum.py - sum of the digits of a number
num = int(input("Enter a positive whole number: "))
total = 0
while num > 0:
    digit = num % 10      # last digit
    total += digit
    num = num // 10       # remove the last digit
print("Sum of digits:", total)
```

```text
Enter a positive whole number: 4725
Sum of digits: 18
```

4. **Trace it.**

| Iteration | num at start | digit | total | num after |
|---|---|---|---|---|
| 1 | 4725 | 5 | 5 | 472 |
| 2 | 472 | 2 | 7 | 47 |
| 3 | 47 | 7 | 14 | 4 |
| 4 | 4 | 4 | 18 | 0 |

After iteration 4, `num > 0` is False, so the loop ends with `total` = 18.
:::

::: try
Reverse the digits of 472 to get 274. Use `rev = rev * 10 + digit` in place of `total += digit`. Step 1: start with `num = 472` and `rev = 0`. Step 2 (iteration 1): `digit = 2`, `rev = 0 * 10 + 2 = 2`, `num = 47`. Complete the trace table for passes 2 and 3 and give the final value of `rev`.
:::

### Sentinel loops
Sometimes the user decides how many values to enter. A **sentinel** is a special value that means "stop", such as 0. A **sentinel loop** keeps reading values until the sentinel arrives. A canteen cashier adds the day's sales:

```python
# sales.py - add sales until 0 is entered (0 is the sentinel)
total = 0
sale = int(input("Sale amount (0 to stop): "))
while sale != 0:
    total += sale
    sale = int(input("Sale amount (0 to stop): "))
print("Total sales: Rs", total)
```

```text
Sale amount (0 to stop): 180
Sale amount (0 to stop): 250
Sale amount (0 to stop): 90
Sale amount (0 to stop): 0
Total sales: Rs 520
```

The first `input()` is before the loop, so the condition has a value to test. The second is the last line of the body, so each new value is tested before it is added. The sentinel 0 is never added.

### Input validation
**Input validation** means checking that the user's input is sensible before using it. A `while` loop can keep asking until the input is valid:

```python
# valid_marks.py - keep asking until marks are 0 to 100
marks = int(input("Enter marks (0-100): "))
while marks < 0 or marks > 100:
    print("Invalid! Marks must be from 0 to 100.")
    marks = int(input("Enter marks (0-100): "))
print("Marks accepted:", marks)
```

```text
Enter marks (0-100): 120
Invalid! Marks must be from 0 to 100.
Enter marks (0-100): -5
Invalid! Marks must be from 0 to 100.
Enter marks (0-100): 85
Marks accepted: 85
```

### Infinite loops and how to stop them
An **infinite loop** is a loop whose condition never becomes `False`, so it never ends. The usual cause is forgetting to update the loop variable:

```python
# forever.py - a bug: count never changes, so this never stops
count = 1
while count <= 5:
    print(count)
```

It prints `1` again and again. To stop a running program, press **Ctrl+C** (hold Ctrl, press C) in the terminal or IDLE Shell. Python stops it with a `KeyboardInterrupt` error:

```text
1
1
1
...
Traceback (most recent call last):
  File "forever.py", line 4, in <module>
    print(count)
KeyboardInterrupt
```

The fix is to add `count += 1` inside the body. Some loops are infinite **on purpose**, written as `while True:`. They must contain a `break` statement to leave (topic 4.3). Python has no separate "do-while" loop; `while True` with `break` does that job.

### The for loop and range()
A **`for` loop** takes the items of a **sequence** (an ordered collection, such as a range of numbers or the characters of a string) one at a time. On each iteration, the loop variable holds the next item.

```text
for variable in sequence:
    statements      # run once for each item
```

```mermaid
%% caption: Figure 4.6 — Flowchart of a for loop
flowchart TD
  A{Any items left?} -->|Yes| B[Take next item]
  B --> C[Run loop body]
  C --> A
  A -->|No| D[Statement after loop]
```

The function **`range()`** produces a sequence of whole numbers. It has three forms:

- `range(stop)`: 0, 1, 2, ... up to **but not including** `stop`.
- `range(start, stop)`: from `start` up to but not including `stop`.
- `range(start, stop, step)`: from `start`, jumping by `step`. A **negative step** counts down, so `stop` should be smaller than `start`; otherwise the range is empty (no error).

To see the numbers, we put the range inside `list()`, which shows them in square brackets. (Lists are Unit 5.)

```python
>>> list(range(5))
[0, 1, 2, 3, 4]
>>> list(range(1, 6))
[1, 2, 3, 4, 5]
>>> list(range(2, 11, 2))
[2, 4, 6, 8, 10]
>>> list(range(10, 0, -1))
[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
>>> list(range(10, 0, -3))
[10, 7, 4, 1]
>>> list(range(5, 1))
[]
>>> range(1, 10, 0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: range() arg 3 must not be zero
```

`range(5, 1)` is empty because you cannot count up from 5 to 1 with step +1, so a `for` loop over it runs 0 times. To count down, give a negative step.

| Call | Numbers | Count |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | 5 |
| `range(1, 6)` | 1 2 3 4 5 | 5 |
| `range(2, 11, 2)` | 2 4 6 8 10 | 5 |
| `range(10, 0, -1)` | 10 9 8 ... 1 | 10 |
| `range(10, 0, -3)` | 10 7 4 1 | 4 |

A simple rule: `range(1, n + 1)` gives exactly 1 to `n`.

::: {.example title="Multiplication table"}
Print the multiplication table of any number from 1 to 10.

1. **The count is known (10 lines)**, so use `for`, not `while`.
2. **`range(1, 11)`** gives 1 to 10, because the stop value 11 is not included.
3. **Each line** prints `n x i = n * i`.

```python
# table.py - multiplication table of n
n = int(input("Table of: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
```

```text
Table of: 7
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```
:::

### Looping over a string
A string is a sequence of characters, so `for` can visit each character. To count the vowels in a word, we test each character with the `in` operator: `ch in "aeiouAEIOU"` is `True` when `ch` is one of those letters.

```python
# vowels.py - count the vowels in a word
word = "Kathmandu"
count = 0
for ch in word:
    if ch in "aeiouAEIOU":
        count += 1
print("Vowels:", count)
```

```text
Vowels: 3
```

The loop runs 9 times, once per letter; `count` grows at `a`, `a` and `u`.

### Factorial and Fibonacci
The **factorial** of `n`, written `n!`, is $n! = 1 \times 2 \times 3 \times \dots \times n$, where $n$ is a positive whole number (and $0! = 1$). So $5! = 120$.

```python
# factorial.py - n! with a for loop
n = int(input("Enter n: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial of", n, "is", fact)
```

```text
Enter n: 5
Factorial of 5 is 120
```

| i | fact after `fact *= i` |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

`fact` starts at 1, not 0: multiplying by 0 would make every answer 0. For `n = 0` the loop runs 0 times and prints 1, which is correct.

The **Fibonacci sequence** starts 0, 1, and each next term is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, ...

```python
# fibonacci.py - first n Fibonacci numbers
n = int(input("How many terms? "))
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
```

```text
How many terms? 10
0 1 1 2 3 5 8 13 21 34
```

Two details from Unit 2 matter here. `print(a, end=" ")` ends with a space instead of a new line, so the terms stay on one line; the final `print()` moves to a new line. `a, b = b, a + b` computes both right-hand values first, then assigns them, so `a` gets the old `b` and `b` gets the old sum.

### Nested loops and patterns
A **nested loop** is a loop inside the body of another loop. For **each** iteration of the outer loop, the inner loop runs **completely**. Patterns use this: the outer loop chooses the row, the inner loop prints that row's items.

```python
# triangle.py - right-angled triangle of stars
rows = 4
for i in range(1, rows + 1):      # row number 1 to 4
    for j in range(i):            # row i has i stars
        print("*", end=" ")
    print()                       # new line after each row
```

```text
*
* *
* * *
* * * *
```

| i (row) | inner `range(i)` | stars printed |
|---|---|---|
| 1 | 0 | 1 |
| 2 | 0, 1 | 2 |
| 3 | 0, 1, 2 | 3 |
| 4 | 0, 1, 2, 3 | 4 |

Change the outer range and you get other exam favourites. An inverted triangle counts down with a negative step, and a number triangle prints `j` in place of `*`:

```python
# patterns.py - inverted triangle, then number triangle
rows = 4
for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```

```text
* * * *
* * *
* *
*
1
1 2
1 2 3
1 2 3 4
```

For a **pyramid**, first print spaces, then stars. Here `" " * k` uses string repetition: text times a whole number repeats the text, so `"ab" * 3` is `"ababab"`.

```python
# pyramid.py - centred pyramid of stars
rows = 4
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")   # rows - i spaces
    print("* " * i)                   # i stars
```

```text
   *
  * *
 * * *
* * * *
```

### Choosing between while and for

| Criterion | `while` loop | `for` loop |
|---|---|---|
| Repeats | while a condition is True | once for each item of a sequence |
| Number of iterations | often not known in advance | known: the length of the sequence |
| Loop variable | you start and update it yourself | updated automatically |
| Risk of infinite loop | yes, if you forget the update | no (over a range or string) |
| Typical use | sentinel input, validation, digits of a number | counting, tables, strings, patterns |

Any `for` loop over a range can be written as a `while` loop, but `for` is shorter and safer when the count is known.

::: misconception
"`range(1, 10)` gives 1 to 10." It is tempting because 10 is written in the call. But the stop value is **never** included: `range(1, 10)` gives 1 to 9. To include 10, write `range(1, 11)`. This "off by one" mistake is the most common loop bug.
:::

::: misconception
"A `while` loop checks its condition all the time, so it stops the moment the condition becomes False." No: the condition is checked only at the **top** of each iteration. If the variable changes in the middle of the body, the rest of the body still runs before the next check.
:::

::: keyidea
Use `while` when you repeat *until something happens*, and `for` when you repeat *for each item* of a known sequence; `range(start, stop, step)` never includes `stop`.
:::

::: check
1. List the values that `for i in range(3, 15, 4):` gives `i`. How many times does the body run?
2. Explain why a sentinel loop is written with `while` and not with `for`.
3. In `digit_sum.py`, what goes wrong if you forget the line `num = num // 10`? How would you stop the program?
:::

## 4.3 Continue, assert, pass, return statements
You search 60 answer sheets for roll number 23. Once you find it, do you keep turning pages? No, you stop. You skip sheets of absent students. Python has statements for these jobs: stop the loop, skip one item, and give a result back (jumps), plus do nothing for now and check an assumption.

::: definition
A **jump statement** moves control to another place in the program, instead of the next line. Python's jump statements are:

- **`break`**: ends the nearest loop it is inside (the *nearest enclosing loop*) at once. The program continues after that loop.
- **`continue`**: skips the rest of the current iteration and goes to the next iteration of the loop.
- **`return`**: ends a function and sends a value back to the line that used (called) the function.

Two more statements in this topic are **not** jump statements:

- **`pass`** does nothing. It is a placeholder where Python needs a statement.
- **`assert`** checks a condition. If the condition is `True`, the program simply goes on to the next line. If it is `False`, the program stops with an `AssertionError`.
:::

In plain words: `break` = "stop the loop", `continue` = "skip to the next one", `pass` = "nothing here yet", `assert` = "this must be true", `return` = "here is my answer".

The syllabus names `continue` but not `break`. You cannot understand one without the other, so we learn both.

### break
```mermaid
%% caption: Figure 4.7 — break and continue inside a loop
flowchart TD
  A{Loop condition True?} -->|No| X[After the loop]
  A -->|Yes| B[Start of body]
  B --> C{break condition?}
  C -->|Yes| X
  C -->|No| D{continue condition?}
  D -->|Yes| A
  D -->|No| E[Rest of body]
  E --> A
```

Compare the two side by side. The only difference is one word:

```python
# break_demo.py - stop the loop at 4
for n in range(1, 8):
    if n == 4:
        break
    print(n, end=" ")
print("| loop over")
```

```text
1 2 3 | loop over
```

```python
# continue_demo.py - skip 4 only
for n in range(1, 8):
    if n == 4:
        continue
    print(n, end=" ")
print("| loop over")
```

```text
1 2 3 5 6 7 | loop over
```

With `break`, the loop ends when `n` is 4. With `continue`, only the `print` for 4 is skipped; the loop goes on to 5, 6 and 7.

`break` is how a deliberate `while True` loop ends. This shop bill reads prices until 0. Compare it with `sales.py`: the `input()` line is now written only once.

```python
# shop_bill.py - add prices until 0, using while True and break
total = 0
while True:
    price = int(input("Price (0 to finish): "))
    if price == 0:
        break
    total += price
print("Total: Rs", total)
```

```text
Price (0 to finish): 150
Price (0 to finish): 60
Price (0 to finish): 0
Total: Rs 210
```

In a nested loop, `break` leaves only the **inner** loop that contains it; the outer loop carries on.

### continue
`continue` is useful when some items should be ignored but the loop must go on. Here, invalid marks are skipped and not added:

```python
# marks_total.py - add 4 marks, skipping invalid ones
total = 0
for i in range(4):
    m = int(input("Marks: "))
    if m < 0 or m > 100:
        print("Ignored: not valid marks.")
        continue
    total += m
print("Total of valid marks:", total)
```

```text
Marks: 70
Marks: 105
Ignored: not valid marks.
Marks: 88
Marks: 60
Total of valid marks: 218
```

Careful with `continue` in a `while` loop: if the update line comes after `continue`, it is skipped too, and the loop may never end. Update the loop variable **before** `continue`.

### The else clause of a loop
A `for` or `while` loop may have an `else` block. The **loop `else`** runs when the loop ends normally (the sequence ran out or the condition became False). It does **not** run if the loop ended with `break`. This is perfect for searching: `break` means "found", `else` means "searched everything, not found".

::: {.example title="Prime check with break and for-else"}
A **prime number** is a whole number greater than 1 whose only divisors are 1 and itself, such as 2, 3, 5, 7, 13. Check whether `n` is prime.

1. **Try every possible divisor** `d` from 2 to `n - 1`: `range(2, n)`.
2. **If any `d` divides `n`** (`n % d == 0`), `n` is not prime. Print it and `break`; there is no need to test more.
3. **If the loop finishes without `break`,** no divisor was found, so the loop's `else` prints "prime".

```python
# prime.py - is n a prime number?
n = int(input("Enter a whole number (2 or more): "))
for d in range(2, n):
    if n % d == 0:
        print(n, "is not prime; it is divisible by", d)
        break
else:
    print(n, "is prime.")
```

```text
Enter a whole number (2 or more): 21
21 is not prime; it is divisible by 3

Enter a whole number (2 or more): 13
13 is prime.
```

4. **Trace 21.** `d = 2`: `21 % 2` is 1, go on. `d = 3`: `21 % 3` is 0, so print and `break`. The `else` is skipped.
5. **Trace 13.** `d` takes 2, 3, ..., 12; every remainder is non-zero, so no `break`. The loop ends normally and `else` runs.
6. **Know the limit.** For 1 or less, `range(2, n)` is empty, so the `else` would wrongly say "prime". That is why the prompt asks for 2 or more. The `is_prime()` function later in this topic adds an `if n < 2` test to handle these inputs.

The `else` lines up with `for`, not with `if`. That alignment is how Python knows it is a loop `else`.
:::

### pass
Python does not allow an empty block. If you plan to write a block later, put `pass` there:

```python
# plan.py - pass as a placeholder
marks = 35
if marks >= 40:
    pass            # certificate printing will be written later
else:
    print("Please apply for the re-exam.")
```

```text
Please apply for the re-exam.
```

Without `pass`, the `if` block is empty and Python reports `IndentationError: expected an indented block after 'if' statement on line 3`. You will also use `pass` for an empty function while planning a program (Unit 5).

`pass` and `continue` are different. `pass` does nothing and the body goes on; `continue` jumps to the next iteration:

```python
# pass_vs_continue.py
for ch in "abc":
    if ch == "b":
        pass
    print(ch, end=" ")
print()
for ch in "abc":
    if ch == "b":
        continue
    print(ch, end=" ")
print()
```

```text
a b c
a c
```

### assert
**`assert`** is a check that a programmer puts in the code: "at this point, this must be true". The syntax is:

```text
assert condition, "message"
```

If the condition is `True`, nothing happens. If it is `False`, Python raises an **AssertionError** (an error that stops the program) and shows the message. The message is optional.

```python
>>> marks = 85
>>> assert 0 <= marks <= 100, "marks must be 0 to 100"
>>> marks = 105
>>> assert 0 <= marks <= 100, "marks must be 0 to 100"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AssertionError: marks must be 0 to 100
>>> assert marks < 100
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AssertionError
```

`0 <= marks <= 100` is a **chained comparison**: it means `0 <= marks and marks <= 100`. The first `assert` passes silently. The second stops with our message. The third has no message, so the error has no text after `AssertionError`.

Use `assert` to catch **your own** mistakes while developing, for example to check a calculation:

```python
# percent.py - assert checks our own calculation
obtained = 450
full = 500
percent = obtained * 100 / full
assert 0 <= percent <= 100, "percentage out of range"
print("Percentage:", percent)
```

```text
Percentage: 90.0
```

Do **not** use `assert` to check user input. Running Python with the `-O` (optimise) option, as in `python -O prog.py`, removes all `assert` statements. Use `if` or a `while` validation loop for input.

### return (a first look)
A **function** is a named block of code that does one job; you have used `print()`, `input()` and `range()`. To **call** a function means to run it by writing its name with brackets, such as `print("Hi")`; the line that calls it is the **caller**. You can make your own functions with **`def`**. The **`return`** statement ends the function and sends a value back to the caller. Unit 5 covers functions fully; here is just enough to see `return`.

```python
# square.py - a first function with return
def square(n):
    return n * n

print(square(4))
print(square(9) + 1)
```

```text
16
82
```

`def square(n):` defines a function named `square` that receives a value `n`. Its indented body is the function's block. `square(4)` **calls** it with `n = 4`; `return n * n` sends 16 back, and `print` shows it.

`return` ends the function **immediately**, even from inside a loop. That makes a short prime test:

```python
# is_prime.py - return stops the function at once
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False     # divisor found: stop now
    return True              # loop finished: no divisor

for k in range(1, 20):
    if is_prime(k):
        print(k, end=" ")
print()
```

```text
2 3 5 7 11 13 17 19
```

A function with no `return` sends back the special value `None` ("nothing"). `return` is allowed only inside a function; outside one, Python reports `SyntaxError: 'return' outside function`.

::: try
Using `continue`, print the numbers from 1 to 15 that are **not** multiples of 3, on one line. Step 1: `for n in range(1, 16):`. Step 2: `if n % 3 == 0:` followed by `continue`. Write the last two lines and the exact output.
:::

| Statement | What it does | Where it is used | After it runs |
|---|---|---|---|
| `break` | ends the loop | inside a loop | first line after the loop; loop `else` skipped |
| `continue` | skips the rest of this iteration | inside a loop | next iteration (condition checked again) |
| `pass` | nothing | anywhere a statement is required | the next line |
| `assert` | checks a condition | anywhere | next line if True; AssertionError if False |
| `return` | ends a function, gives back a value | inside a function only | back to the caller |

::: misconception
"`continue` ends the loop." It is tempting because the word sounds like "go on to the end". In fact `continue` only ends the **current iteration**; the loop goes on with the next item. `break` ends the whole loop.
:::

::: misconception
"`assert` is a function, so I write `assert(x > 0, "x must be positive")`." With brackets, Python sees one tuple (a pair of values, Unit 6), which is never empty and therefore always counts as true. The assert never fails. Python even warns: `SyntaxWarning: assertion is always true, perhaps remove parentheses?` Write `assert x > 0, "x must be positive"` without brackets.
:::

::: keyidea
`break` stops a loop, `continue` skips to its next iteration, `pass` fills an empty block, `assert` stops the program when a must-be-true condition is false, and `return` ends a function with a result.
:::

::: check
1. Predict the output of this code. Then change `continue` to `break` and predict again.

```python
for n in range(1, 6):
    if n % 2 == 0:
        continue
    print(n, end=" ")
```

2. When does the `else` block of a `for` loop run? Explain why it is useful in a prime check.
3. A classmate uses `assert age >= 18, "too young"` to check the age a user types. What could go wrong? What should they use?
:::

## Connections
This unit builds directly on Unit 3. Every condition you wrote uses relational operators (`>=`, `==`) and Boolean operators (`and`, `or`). The digit programs use `%` and `//`, and every counter uses compound assignment (`+=`, `*=`). From Unit 2 came `input()`, `int()` and `print()` with `end`.

Unit 5 depends on this unit. Functions use `def` and `return`, which you met here. Lists are processed with `for` loops, and recursion (a function calling itself) is another way to compute factorial and Fibonacci. Later, Unit 6 loops over tuples and dictionaries, and Unit 7 reads a file line by line with a `for` loop.

In industry, every program is built from these three ideas: sequence, selection (`if`) and iteration (loops). A banking app's PIN check, a mobile app's retry on a failed network request, and an exam result system all use them.

## Summary
- A control statement changes the normal top-to-bottom order of a program; Python groups each block by indentation after a colon.
- `if` runs a block only when its condition is True; `if-else` chooses exactly one of two blocks.
- In an `if-elif-else` ladder, only the first true condition's block runs, so put the strictest condition first.
- A nested `if` puts one decision inside another; `value1 if condition else value2` is a one-line choice of value.
- A `while` loop repeats while its condition is True; it needs a start, a test and an update, or it becomes infinite (stop it with Ctrl+C).
- A `for` loop runs once for each item of a sequence; `range(start, stop, step)` never includes `stop`, and a negative step counts down.
- In nested loops, the inner loop runs completely for each iteration of the outer loop; this prints star and number patterns.
- `break` ends a loop, `continue` skips to the next iteration, and a loop's `else` runs only if no `break` happened.
- `pass` does nothing; `assert condition, "message"` raises AssertionError when the condition is False; `return` ends a function and gives back a value.
- A trace table records variable values after each iteration and is the best way to predict a loop's output.

## Key terms
| Term | Meaning |
|---|---|
| Flow of control | the order in which a program's statements run |
| Control statement | a statement that changes the normal top-to-bottom order of a program |
| Condition | an expression whose value is True or False |
| Decision-making (selection) statement | a statement that runs a block only if a condition is True: `if`, `if-else`, `if-elif-else` |
| Block (suite) | a group of statements indented under a line ending with `:` |
| Indentation | spaces at the start of a line; in Python it marks blocks (standard: 4 spaces) |
| IndentationError | the error Python gives when the indentation breaks the grammar rules |
| if-elif-else ladder | a chain of conditions where only the first true one's block runs |
| Nested if | an `if` statement inside another `if` or `else` block |
| Conditional expression | `value1 if condition else value2`, a one-line choice of value |
| Loop (iteration statement) | a statement that repeats a block of code |
| Iteration | one run of the loop body |
| Loop body | the indented block that a loop repeats |
| Loop variable (counter) | a variable that changes on each iteration and usually controls the loop |
| while loop | a loop that repeats while its condition is True |
| Trace table | a table of variable values after each step, made by running code by hand |
| Sentinel | a special input value that means "stop" |
| Input validation | checking that input is sensible before using it |
| Infinite loop | a loop whose condition never becomes False |
| for loop | a loop that runs once for each item of a sequence |
| Sequence | an ordered collection of items, such as a range or a string |
| range() | a function that produces a sequence of whole numbers from start to stop (excluded) in steps |
| Nested loop | a loop inside the body of another loop |
| Jump statement | a statement that moves control to another place in the program: `break`, `continue`, `return` |
| break | ends the nearest loop it is inside (the nearest enclosing loop) at once |
| continue | skips the rest of the current iteration and starts the next one |
| Loop else | a block after a loop that runs only if the loop ended without `break` |
| pass | a statement that does nothing; a placeholder |
| assert | checks a condition and raises AssertionError if it is False |
| AssertionError | the error raised by a failed `assert` |
| Function | a named block of code that does one job; defined with `def` |
| Call, caller | to call a function is to run it by its name with brackets; the caller is the line that calls it |
| return | ends a function and sends a value back to the caller |
| Prime number | a whole number greater than 1 whose only divisors are 1 and itself |

## Practice questions

### Short answer
**Q1.** What is a loop? Name the two loop statements in Python. *[2 marks · Remember]*

**Q2.** Differentiate between `break` and `continue` statements. *[2 marks · Understand]*

**Q3.** Write the output of the following code: `for i in range(10, 0, -3): print(i, end=" ")` *[2 marks · Apply]*

**Q4.** What is the use of the `pass` statement? Give an example. *[2 marks · Remember]*

**Q5.** What happens when the condition of an `assert` statement is False? Write an `assert` statement that checks that `age` is positive, with a message. *[2 marks · Understand]*

**Q6.** Rewrite the following code as one line, using a conditional expression. *[2 marks · Apply]*

```python
if x > y:
    big = x
else:
    big = y
```

**Q7.** Find and correct the errors in this code. *[2 marks · Apply]*

```text
if n % 2 = 0:
print("even")
```

**Q8.** For a whole number `n`, what is `n & 1` when `n` is odd and when it is even? Use it in an `if-else` that prints "even" or "odd". *[2 marks · Apply]* *(links Unit 3)*

### Medium answer
**Q9.** Explain the `if-elif-else` ladder with its syntax, a flowchart and an example program. *[5 marks · Understand]*

**Q10.** Write a program to check whether a year entered by the user is a leap year. Explain the logic. *[5 marks · Apply]*

**Q11.** Differentiate between `while` and `for` loops with an example of each. *[5 marks · Analyse]*

**Q12.** Write a program to find the sum of the digits of a number. Show its trace table for the input 506. *[5 marks · Apply]*

**Q13.** Write a program that reads numbers with `input()` until the user enters 0, then prints how many numbers were entered and their average. Explain why 0 is called a sentinel. *[5 marks · Apply]* *(links Unit 2)*

### Long answer
**Q14.** Explain the `break`, `continue`, `pass`, `assert` and `return` statements with an example of each. *[10 marks · Understand]*

**Q15.** What is a nested loop? Write programs to print (a) a right-angled triangle of stars and (b) the number triangle shown below, for 4 rows. Explain how the loops work with a trace of the loop variables. *[10 marks · Apply]*

```text
1
1 2
1 2 3
1 2 3 4
```

**Q16.** Write a program to check whether a number is prime using a `for` loop with `break` and `else`. Explain when the `else` block runs, and trace your program for 15 and for 7. *[10 marks · Analyse]*

### Application
**Q17.** A momo shop in Pokhara sells veg momo (code 1, Rs 180 a plate), chicken momo (code 2, Rs 220) and tea (code 3, Rs 60). The cashier wants a program that repeatedly asks for an item code and quantity until the code 0 is entered, ignores unknown codes with a message, and at the end prints the total. Bills above Rs 1000 get 10% off (in whole rupees). Write the program, show a sample run, and justify each control statement you used. *[10 marks · Create]* *(links Unit 3)*

## Answers

### Before you start
1. `17 % 5` is `2` (the remainder of 17 ÷ 5) and `17 // 5` is `3` (the whole-number part of the quotient).
2. `False`. `5 > 3` is True but `2 > 4` is False, and `and` is True only when both sides are True.
3. `x` is a `str` (the text `"20"`), because `input()` always returns text. Use `int(x)`, or write `x = int(input("Age: "))`, to get the number 20.

### 4.1 Decision making statement-if-else, if-elif-else
1. It prints only `A`. `7 > 5` is True, so the first block runs and Python skips the rest of the ladder. `x > 3` is also true, but it is never checked.
2. `=` is the assignment operator; it cannot be used inside a condition, so Python gives a SyntaxError. To compare, use `==`: `if n % 2 == 0:`.
3. One answer:

```python
# largest4.py - largest of four numbers
a = 12
b = 45
c = 30
d = 51
if a >= b and a >= c and a >= d:
    largest = a
elif b >= c and b >= d:
    largest = b
elif c >= d:
    largest = c
else:
    largest = d
print("Largest:", largest)
```

```text
Largest: 51
```

The `and` ladder is easier to read and to extend; the nested version would need three levels of `if` and many more lines. (Another good method: start with `largest = a`, then `if b > largest: largest = b`, and the same for `c` and `d`.)

**Your turn:**

```python
# cinema.py - ticket price by age
age = int(input("Enter age: "))
if age < 12:
    price = 200
elif age >= 60:
    price = 250
else:
    price = 400
print("Ticket price: Rs", price)
```

```text
Enter age: 65
Ticket price: Rs 250
```

### 4.2 Loop Control Statements- while loop, for loop
1. 3, 7, 11. The next value, 15, is the stop value and is not included. The body runs 3 times.
2. In a sentinel loop we do not know in advance how many values the user will enter. A `for` loop over a range needs the count before it starts; a `while` loop just keeps going until the condition (`value != sentinel`) becomes False.
3. `num` never changes, so `num > 0` stays True for ever: an infinite loop. `total` keeps growing by the same digit and nothing is printed. Press Ctrl+C to stop it (Python shows `KeyboardInterrupt`).

**Your turn:**

| Iteration | num at start | digit | rev | num after |
|---|---|---|---|---|
| 1 | 472 | 2 | 2 | 47 |
| 2 | 47 | 7 | 27 | 4 |
| 3 | 4 | 4 | 274 | 0 |

Now `num > 0` is False, so the loop ends. The final value is `rev = 274`.

### 4.3 Continue, assert, pass, return statements
1. With `continue`: `1 3 5` (even numbers are skipped). With `break`: `1` only, because the loop ends when `n` is 2.
2. It runs when the loop ends normally, without `break`. In a prime check, `break` happens only when a divisor is found, so reaching the `else` means no divisor exists and the number is prime. No extra "found" variable is needed.
3. `assert` statements are removed when Python runs with the `-O` option, so the check may silently disappear. Also, a failed assert crashes the program with an error instead of asking again. Use an `if` statement or a `while` validation loop for user input.

**Your turn:**

```python
# skip3.py - numbers 1 to 15 that are not multiples of 3
for n in range(1, 16):
    if n % 3 == 0:
        continue
    print(n, end=" ")
print()
```

```text
1 2 4 5 7 8 10 11 13 14
```

### Practice questions
**Q1.** A loop is a statement that repeats a block of code, either while a condition is True or once for each item of a sequence. Python has two loop statements: the `while` loop and the `for` loop.

**Q2.** `break` ends the whole loop at once, and the program continues after the loop (a loop `else` is skipped). `continue` ends only the current iteration and moves to the next one. Example: in `for n in range(1, 8)`, testing `n == 4`, `break` prints `1 2 3`, while `continue` prints `1 2 3 5 6 7`.

**Q3.** `range(10, 0, -3)` starts at 10 and steps down by 3, stopping before 0:

```python
# q3.py
for i in range(10, 0, -3):
    print(i, end=" ")
```

```text
10 7 4 1
```

**Q4.** `pass` is a statement that does nothing. It is used as a placeholder where Python needs a statement but you have nothing to write yet, because an empty block gives an IndentationError. Example: `if marks >= 40:` followed by an indented `pass`, with the real code to be written later.

**Q5.** Python raises an `AssertionError`, which stops the program and shows the message if one is given. Example: `assert age > 0, "age must be positive"`.

**Q6.** `big = x if x > y else y`

**Q7.** Two errors. `=` is assignment and cannot be used in a condition (SyntaxError); use `==`. The `print` line must be indented to form the block (IndentationError). Correct code:

```python
# q7.py
n = 10
if n % 2 == 0:
    print("even")
```

```text
even
```

**Q8.** `n & 1` keeps only the last binary digit (bit) of `n`. Odd numbers end in binary 1, so `n & 1` is 1; even numbers end in 0, so it is 0.

```python
# q8.py
n = 13
if n & 1 == 0:
    print("even")
else:
    print("odd")
```

```text
odd
```

(`&` binds more tightly than `==`, so `n & 1 == 0` means `(n & 1) == 0`; writing the brackets is clearer.)

**Q9.** Marking points:

- Purpose: choosing one of three or more paths; `elif` means "else if" (1)
- Syntax with `if`, one or more `elif`, optional `else`, colons and indentation (1)
- Working: conditions tested top to bottom; only the first true block runs; `else` runs when none is true (1)
- Correct flowchart (1)
- Correct example program with output (1)

Model answer: An `if-elif-else` ladder is used when a program must choose one of three or more paths. `elif` means "else if".

```text
if condition1:
    block1
elif condition2:
    block2
else:
    block3
```

Python tests the conditions from top to bottom. It runs the block of the **first** condition that is True and skips all the others. If no condition is True, the `else` block runs. So exactly one block runs. The order matters: put the strictest condition first. Flowchart:

```mermaid
%% caption: Figure 4.8 — General if-elif-else ladder
flowchart TD
  A{condition1?} -->|True| B[block1]
  A -->|False| C{condition2?}
  C -->|True| D[block2]
  C -->|False| E[else: block3]
  B --> F[Next statement]
  D --> F
  E --> F
```

Example: the grade program `grade.py` in topic 4.1 reads marks and uses `if marks >= 80` (A), `elif marks >= 65` (B), `elif marks >= 50` (C), `elif marks >= 40` (D) and `else` (F). For 72, the first test is False and the second is True, so it prints `Grade: B`. Because the tests are in decreasing order, `elif marks >= 65` really means 65 to 79.

**Q10.** Marking points:

- Rule: divisible by 4, except century years, which must be divisible by 400 (1)
- Reading the year with `int(input())` (1)
- Correct conditions with `%` in the right order (2)
- Sample output and explanation (1)

Model answer: In the Gregorian calendar, a year is a leap year if it is divisible by 4, except that century years (divisible by 100) must also be divisible by 400. "Divisible by k" means the remainder `year % k` is 0.

```python
# leap2.py - leap year with one condition
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")
```

```text
Enter a year: 1900
1900 is not a leap year.

Enter a year: 2024
2024 is a leap year.
```

The left part of `or` accepts ordinary leap years such as 2024 (divisible by 4, not by 100). The right part accepts century leap years such as 2000. 1900 is divisible by 100 but not by 400, so both parts are False and it is not a leap year. (The `if-elif` ladder in topic 4.1, testing 400, then 100, then 4, is equally correct.)

**Q11.** Marking points:

- `while`: repeats while a condition is True; condition checked before each iteration (1)
- `for`: runs once for each item of a sequence such as `range()` or a string (1)
- Differences: count known or not; manual vs automatic update; infinite-loop risk; typical uses (2)
- One correct example of each (1)

Model answer:

| Point | `while` loop | `for` loop |
|---|---|---|
| Repeats | while a condition is True | once for each item of a sequence |
| Iterations | often unknown in advance | known: length of the sequence |
| Loop variable | started and updated by the programmer | updated automatically |
| Infinite loop risk | yes, if the update is forgotten | no, over a range or string |
| Use | sentinel input, validation, digits | counting, tables, strings, patterns |

`while` example (count is unknown): `num = 4725`, `total = 0`, then `while num > 0:` with `total += num % 10` and `num = num // 10` in the body gives `total` = 18, the sum of the digits. `for` example (count is known): `for i in range(1, 11): print(7, "x", i, "=", 7 * i)` prints the 10 lines of the table of 7. Any `for` over a range can be rewritten as a `while`, but `for` is shorter and safer when the number of iterations is known.

**Q12.** Marking points:

- Correct loop condition `num > 0` (1)
- Last digit with `% 10`, removal with `// 10`, accumulation with `+=` (2)
- Correct trace table for 506 (1)
- Correct final answer 11 (1)

Model answer: the program is `digit_sum.py` in topic 4.2. With input 506:

```text
Enter a positive whole number: 506
Sum of digits: 11
```

| Iteration | num at start | digit | total | num after |
|---|---|---|---|---|
| 1 | 506 | 6 | 6 | 50 |
| 2 | 50 | 0 | 6 | 5 |
| 3 | 5 | 5 | 11 | 0 |

`num % 10` gives the last digit and `num // 10` removes it. The zero digit adds nothing but still takes one iteration. After pass 3, `num > 0` is False, so the program prints 11 (5 + 0 + 6).

**Q13.** Marking points:

- Sentinel explained: a special value that means "stop" and is not part of the data (1)
- First `input()` before the loop and the next one at the end of the body (or `while True` with `break`) (1)
- Count and total updated correctly with `+=` (1)
- Average computed with `/` only if the count is not zero (1)
- Sample run (1)

Model answer: A sentinel is a special input value that means "stop"; it is not part of the data, so it is never counted. Here 0 is the sentinel.

```python
# average.py - count and average until 0 is entered
count = 0
total = 0
num = int(input("Number (0 to stop): "))
while num != 0:
    count += 1
    total += num
    num = int(input("Number (0 to stop): "))
if count > 0:
    print("Count:", count)
    print("Average:", total / count)
else:
    print("No numbers entered.")
```

```text
Number (0 to stop): 12
Number (0 to stop): 7
Number (0 to stop): 20
Number (0 to stop): 0
Count: 3
Average: 13.0
```

`input()` returns text (Unit 2), so `int()` converts it. The `if count > 0` test avoids dividing by zero when the first number is 0. `/` always gives a float, so the average is `13.0`.

**Q14.** Marking points (2 marks per statement: what it does 1, correct example 1):

- `break`: ends the nearest loop; control goes after the loop
- `continue`: skips the rest of the current iteration; the next iteration starts
- `pass`: does nothing; placeholder for an empty block
- `assert`: checks a condition; AssertionError with optional message if False
- `return`: ends a function and sends a value back; only inside a function

Model answer: `break`, `continue` and `return` are jump statements: they move control to another place in the program. `pass` and `assert` are simple statements that do not jump: `pass` does nothing, and `assert` either lets the program go on or stops it.

*break* ends the nearest loop at once, and the program continues after it; a loop `else` is skipped. In `for n in range(1, 8):` with `if n == 4: break` before `print(n, end=" ")`, the output is `1 2 3`. It is used to stop a search when the item is found, and to leave a `while True` loop.

*continue* skips the rest of the current iteration and starts the next one. With `continue` in place of `break` above, the output is `1 2 3 5 6 7`: only 4 is skipped. It is used to ignore invalid items, such as marks above 100. In a `while` loop, update the loop variable before `continue`.

*pass* does nothing. Python does not allow an empty block, so `pass` fills a block you will write later:

```python
# q14_pass.py
marks = 35
if marks >= 40:
    pass
else:
    print("Re-exam")
```

```text
Re-exam
```

*assert* checks something that must be true: `assert condition, "message"`. If the condition is False, Python raises an AssertionError with the message and stops. `assert 0 <= marks <= 100, "marks must be 0 to 100"` with `marks = 105` gives `AssertionError: marks must be 0 to 100`. It is for catching programmer mistakes, not for checking user input, because `python -O` removes asserts.

*return* ends a function and sends a value back to the caller. It is allowed only inside a function.

```python
# q14_return.py
def square(n):
    return n * n

print(square(6))
```

```text
36
```

**Q15.** Marking points:

- Definition: a loop inside another loop; inner loop runs completely for each outer iteration (2)
- Program (a) correct, with `end=" "` and `print()` for the new line (2)
- Program (b) correct (2)
- Explanation of outer loop = rows, inner loop = items in a row (2)
- Trace of `i` and `j` (2)

Model answer: A nested loop is a loop inside the body of another loop. For each iteration of the outer loop, the inner loop runs completely. In pattern programs, the outer loop chooses the row and the inner loop prints the items of that row.

```python
# q15.py - (a) star triangle and (b) number triangle, 4 rows
rows = 4
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```

```text
*
* *
* * *
* * * *
1
1 2
1 2 3
1 2 3 4
```

`print(..., end=" ")` keeps the items of one row on the same line, separated by spaces. The `print()` after the inner loop is indented under the outer loop only, so it runs once per row and starts a new line.

Trace for (b):

| i (row) | j values (inner loop) | Printed |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1, 2 | 1 2 |
| 3 | 1, 2, 3 | 1 2 3 |
| 4 | 1, 2, 3, 4 | 1 2 3 4 |

In (a), the inner loop `range(i)` runs `i` times, so row `i` has `i` stars. In (b), the inner loop `range(1, i + 1)` gives `j` = 1 to `i`, and printing `j` gives the numbers. In total the inner body runs 1 + 2 + 3 + 4 = 10 times for each pattern.

**Q16.** Marking points:

- Prime defined (1)
- Correct program with `range(2, n)`, `n % d == 0`, `break` and loop `else` (3)
- `else` explained: runs only when the loop ends without `break` (2)
- Trace for 15 (2)
- Trace for 7 (2)

Model answer: A prime number is a whole number greater than 1 whose only divisors are 1 and itself. The program tries every possible divisor from 2 to `n - 1`:

```python
# q16.py - prime check with for-else
n = int(input("Enter a whole number (2 or more): "))
for d in range(2, n):
    if n % d == 0:
        print(n, "is not prime; it is divisible by", d)
        break
else:
    print(n, "is prime.")
```

```text
Enter a whole number (2 or more): 15
15 is not prime; it is divisible by 3

Enter a whole number (2 or more): 7
7 is prime.
```

The `else` belongs to the `for` (it is lined up with `for`, not with `if`). It runs only when the loop ends normally, that is, when `range(2, n)` runs out without a `break`. A `break` happens only when a divisor is found, so reaching `else` proves there is no divisor: the number is prime.

Trace for 15:

| d | 15 % d | Action |
|---|---|---|
| 2 | 1 | try next d |
| 3 | 0 | print "not prime", break |

The `else` is skipped.

Trace for 7:

| d | 7 % d | Action |
|---|---|---|
| 2 | 1 | try next d |
| 3 | 1 | try next d |
| 4 | 3 | try next d |
| 5 | 2 | try next d |
| 6 | 1 | try next d |

The range ends with no `break`, so the `else` prints `7 is prime.` Note that `n = 2` gives an empty range, so the `else` runs at once and correctly reports 2 as prime. For 1 or less the range is also empty, so the program would wrongly say "prime"; this is why the prompt asks for 2 or more. A complete program first tests `if n < 2:` and prints "not prime" for those inputs.

**Q17.** Marking points:

- `while True` loop that ends with `break` when the code is 0 (2)
- `if-elif-else` ladder mapping codes to prices (2)
- Unknown code handled with a message and `continue` (2)
- Total accumulated with `+=`; discount with `if` and `//` (2)
- Sample run and justification of each statement (2)

Model answer:

```python
# momo_bill.py - billing for a momo shop
total = 0
while True:
    code = int(input("Item code (1-3, 0 to finish): "))
    if code == 0:
        break
    if code == 1:
        price = 180        # veg momo
    elif code == 2:
        price = 220        # chicken momo
    elif code == 3:
        price = 60         # tea
    else:
        print("Unknown code, try again.")
        continue
    qty = int(input("Quantity: "))
    total += price * qty
print("Total: Rs", total)
if total > 1000:
    discount = total // 10
    print("Discount: Rs", discount)
    total -= discount
print("Amount to pay: Rs", total)
```

```text
Item code (1-3, 0 to finish): 2
Quantity: 3
Item code (1-3, 0 to finish): 5
Unknown code, try again.
Item code (1-3, 0 to finish): 1
Quantity: 2
Item code (1-3, 0 to finish): 0
Total: Rs 1020
Discount: Rs 102
Amount to pay: Rs 918
```

Justification. The number of items is not known in advance, so a `while` loop is needed, not a `for` loop. `while True` with `break` makes 0 a sentinel without writing `input()` twice. The `if-elif-else` ladder maps exactly one price to each code, and its `else` catches unknown codes. There, `continue` skips the quantity question and goes back to ask for a new code, so a wrong code is never billed. `total += price * qty` uses compound assignment (Unit 3). After the loop, a plain `if` applies the discount only to bills above Rs 1000. `total // 10` is 10% in whole rupees, using floor division from Unit 3. In the sample run, 3 chicken plates (660) and 2 veg plates (360) make Rs 1020, so the discount is Rs 102 and the customer pays Rs 918.

## Further reading
- Allen Downey, *Think Python* (Green Tea Press): the chapters "Conditionals and Recursion" and "Iteration".
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapter on loops and selection statements (`for`, `while`, `if`).
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapters on decision statements and on loop control statements.
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapter on conditionals and loops, and the chapter on errors and exceptions (for `assert`).
- The official Python Tutorial at docs.python.org, section "More Control Flow Tools" (`if`, `for`, `range()`, `break`, `continue`, loop `else`, `pass`, and defining functions).
