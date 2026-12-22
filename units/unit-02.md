# Unit 2: Data Types, Input/Output

## Learning objectives
By the end of this unit you will be able to:

1. Identify Python's character set and the five kinds of tokens in a statement. *(Remember, Apply)*
2. Distinguish `int`, `float`, `complex`, `bool`, `str` and `None` using `type()`, and explain mutability. *(Understand)*
3. Write valid identifiers using Python's naming rules, and recognise keywords. *(Apply)*
4. Use single, multiple and chained assignment, and swap two values. *(Apply)*
5. Read data with `input()`, convert it with `int()` and `float()`, and explain a `ValueError`. *(Apply, Analyse)*
6. Format output with `print()` using `sep`, `end`, f-strings and `format()`. *(Apply)*
7. Explain what `eval()` does and judge when it is unsafe to use. *(Evaluate)*

## Before you start
This unit builds on Unit 1:

- Interactive mode (`>>>`) and script mode (`.py` files) (topic 1.4).
- `print()`, `type()` and dynamic typing (topics 1.1 and 1.6).
- What a SyntaxError is (topic 1.2).

::: check
1. At the `>>>` prompt, `3 * 180` shows `540`. A script that contains only the line `3 * 180` shows nothing. Explain why.
2. In Unit 1, `type(10)` gave `<class 'int'>` and `type("ten")` gave `<class 'str'>`. What does `type()` tell you?
3. What is a SyntaxError? Does Python find it before the program runs or while it runs?
:::

## The big picture
In Unit 1, the momo bill program always used 3 plates at Rs 180. But every customer orders a different number of plates. A real billing program must **ask** for the number, **store** it, **calculate** with it and **show** a neat bill.

This unit gives you these tools: the characters and "words" (tokens) Python understands, the kinds of values (data types) it stores, names for values (variables), reading from the keyboard (`input()`), neat output (`print()`), and one powerful but risky function (`eval()`).

```mermaid
%% caption: Figure 2.1 — Concept map of Unit 2
mindmap
  root((Unit 2))
    Building blocks
      Character set
      Tokens
        Keywords
        Identifiers
        Literals
        Operators and delimiters
    Data
      Core data types
      Variables
      Assignment
    Input and output
      input and conversion
      print and formatting
      eval and safety
```

## 2.1 Python Character Set
Nepali uses letters like क and ख; English uses A to Z. Which characters can you use in Python? Can you use `$`, `@` or even `क`?

::: definition
A **character** is a single letter, digit, symbol or space, such as `A`, `7`, `+` or ` `.

The **character set** of a programming language is the set of all characters that may appear in a program written in that language.

**Unicode** is a world standard that gives every character of every writing system (English, Nepali, Chinese, emoji and more) its own number.
:::

In plain words: the character set is Python's "alphabet". Python 3 uses Unicode, so it is very large. Its main groups are:

| Group | Examples | Used for |
|---|---|---|
| Letters | `A`–`Z`, `a`–`z` | names, keywords, text |
| Digits | `0`–`9` | numbers, names (not first) |
| Special symbols | `+ - * / % = < > ( ) [ ] { } , : . ' " # _ @` | operators, punctuation, comments |
| Whitespace | space, tab, newline (Enter) | separating words, indentation, ending lines |
| Other Unicode characters | `क`, `ñ`, `😀` | mostly inside text; some letters also in names |

A **newline** is the invisible character that ends a line when you press Enter. Python 3 reads source files as **UTF-8** (a common way to store Unicode in a file), so a file can contain Nepali text with no extra setting.

```mermaid
%% caption: Figure 2.2 — Groups in Python's character set
flowchart TD
  A[Python character set] --> B[Letters]
  A --> C[Digits]
  A --> D[Special symbols]
  A --> E[Whitespace]
  A --> F[Other Unicode]
```

### Every character has a number
Inside the computer, each character is stored as a number, its **Unicode code point**. `ord()` gives a character's number; `chr()` does the reverse:

```python
>>> ord("A")
65
>>> ord("a")
97
>>> ord("क")
2325
>>> chr(2325)
'क'
>>> print("नमस्ते, Python!")
नमस्ते, Python!
```

`A` (65) and `a` (97) are different characters, and Python is **case-sensitive**: it treats capital and small letters as different. So `Price` and `price` are two different names. Unicode letters are even allowed in names:

```python
>>> नाम = "Sita"
>>> नाम
'Sita'
```

It works, but most teams use only English letters in names.

::: {.example title="Sorting the characters of a line into groups"}
Classify the characters in this line: `price_2 = 180  # momo`

1. **Letters:** `price` and `momo`.
2. **Digits:** `2` (in the name) and `180`.
3. **Special symbols:** `_` (in the name), `=` (assignment), `#` (starts a comment).
4. **Whitespace:** the spaces, and the invisible newline at the end.
5. **Conclusion:** every character is in Python's character set. A `$` in the name would not be allowed (topic 2.3).
:::

::: misconception
"Nepali text will break my program, because Python understands only English." It is tempting because most code is in English. But Python 3 uses Unicode, so `print("नमस्ते")` works. The real limit: symbols such as `$` and `?` have no meaning in Python and cause a SyntaxError outside strings and comments.
:::

::: keyidea
Python's character set is Unicode: letters, digits, special symbols and whitespace from any language, and Python treats capital and small letters as different.
:::

::: check
1. `ord("B")` gives 66. Without running it, what do you think `ord("C")` gives? Explain.
2. Explain why `Total` and `total` are different names in Python.
3. Which group of the character set does the newline belong to, and what is its job?
:::

## 2.2 Python Core Data Types
A canteen order has the number of plates (3), the price per plate (Rs 180.50), the customer's name ("Hari") and whether it is paid (yes or no). You can multiply a number, but not a name. How does Python know what it can do with each value?

::: definition
A **value** is a piece of data, such as `3`, `180.5` or `"Hari"`. In Python every value is an **object**: a piece of data stored in memory, together with its type.

A **data type** (or simply **type**) is a kind of value. It decides which values are possible and which actions (such as adding) work on them.

A function **returns** a value when it gives a result back to the code that called it. `type(x)` is a built-in function that returns the type of the value `x`.
:::

In plain words: a type is a label, such as "whole number" or "text", that tells Python how to treat a value.

```mermaid
%% caption: Figure 2.3 — Python's core data types
flowchart TD
  A[Core data types] --> B[Numbers]
  A --> C["Text: str"]
  A --> D["Nothing: None"]
  A --> E[Collections]
  B --> B1[int]
  B --> B2[float]
  B --> B3[complex]
  B --> B4[bool]
  E --> E1["list, tuple: Unit 5, 6"]
  E --> E2["set, dict: Unit 6"]
```

### int: whole numbers
An **int** (integer) is a whole number: positive, negative or zero. Python's ints have no fixed size limit except your computer's memory.

```python
>>> type(25)
<class 'int'>
>>> type(-7)
<class 'int'>
>>> 2 ** 100
1267650600228229401496703205376
```

Here `**` means "to the power of" (Unit 3). A normal C integer cannot hold this number.

### float: numbers with a decimal point
A **float** (floating-point number) is a number with a decimal point, such as `180.5`. The letter `e` means "times 10 to the power", so `1.5e3` is $1.5 \times 10^3 = 1500.0$.

```python
>>> type(180.5)
<class 'float'>
>>> 1.5e3
1500.0
>>> 7 / 2
3.5
>>> 0.1 + 0.2
0.30000000000000004
```

This is not a bug. Floats are stored in binary (base 2), where most decimal fractions, such as 0.1, cannot be exact. Almost every language stores decimals this way, so they have the same tiny error. Round floats when printing (topic 2.7).

### complex: numbers with an imaginary part
A **complex** number has a real part and an imaginary part. Mathematicians write $3 + 4i$, where $i = \sqrt{-1}$; Python, like electrical engineers, writes `j`.

```python
>>> z = 3 + 4j
>>> type(z)
<class 'complex'>
>>> z.real
3.0
>>> z.imag
4.0
```

`z.real` and `z.imag` give the two parts, as floats. Here you only need to recognise complex numbers.

### bool: True or False
A **bool** (Boolean) value is either `True` or `False`, the answer to a yes/no question such as "Is the bill paid?". Write the capital letter; `true` is just an unknown name.

```python
>>> paid = True
>>> type(paid)
<class 'bool'>
>>> 500 > 300
True
>>> True + True
2
```

A comparison such as `500 > 300` gives a bool (Unit 3). `bool` is a special kind of `int`: `True` behaves as 1 and `False` as 0, so `True + True` is 2.

### str: text
A **str** (string) is text: a sequence of characters inside single quotes `'...'`, double quotes `"..."` or, for several lines, triple quotes `"""..."""`.

```python
>>> name = "Hari"
>>> type(name)
<class 'str'>
>>> 'Hari' == "Hari"
True
>>> type("25")
<class 'str'>
>>> name
'Hari'
>>> print(name)
Hari
```

Both kinds of quotes make the same string, and `"25"` is text, not a number. At `>>>`, Python shows a string *with* quotes, to tell you it is a str; `print()` shows only the characters.

### None: no value
`None` means "no value" or "nothing here yet". It is the only value of the type `NoneType`.

```python
>>> result = None
>>> type(result)
<class 'NoneType'>
>>> result
>>> print(result)
None
```

At `>>>`, a `None` result shows nothing at all; `print()` shows the word `None`.

### Collections, in brief
Some types hold many values (Units 5 and 6). For now, just recognise them:

```python
>>> type([70, 85, 90])
<class 'list'>
>>> type((27.7, 85.3))
<class 'tuple'>
>>> type({"red", "blue"})
<class 'set'>
>>> type({"momo": 180, "tea": 30})
<class 'dict'>
```

A **list** `[ ]` is an ordered collection you can change; a **tuple** `( )` is one you cannot change; a **set** `{ }` holds unique values in no order; a **dict** (dictionary) `{key: value}` stores pairs, like a menu with prices.

### Mutable and immutable types

::: definition
A **mutable** object can be changed after it is created. An **immutable** object cannot be changed; to get a different value, Python must create a new object.
:::

Below, `[0]` means "the item at position 0", the first item (Unit 5):

```python
>>> marks = [70, 85, 90]
>>> marks[0] = 75
>>> marks
[75, 85, 90]
>>> city = "pokhara"
>>> city[0] = "P"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'str' object does not support item assignment
```

The list changed; the string refused, because strings are immutable. The error report that starts with `Traceback` is called a **traceback**: it shows where the error happened, and its last line names the error. A **TypeError** means an action was used on a type that does not support it.

| Type | Example value | Meaning | Mutable? |
|---|---|---|---|
| `int` | `25`, `-7`, `0` | whole number, any size | no |
| `float` | `180.5`, `1.5e3` | number with a decimal point | no |
| `complex` | `3 + 4j`, `4j` | real and imaginary parts | no |
| `bool` | `True`, `False` | yes/no answer | no |
| `str` | `"Hari"`, `'25'` | text | no |
| `NoneType` | `None` | no value | no |
| `tuple` | `(27.7, 85.3)` | fixed ordered collection | no |
| `list`, `set`, `dict` | `[70, 85]` | collections | yes |

::: {.example title="Choosing data types for a student record"}
For each student, the college office stores the name, roll number, phone number, percentage, whether fees are paid, and the scholarship (not decided yet). Choose a type for each.

1. **Name** `"Anita Gurung"`: text, so `str`.
2. **Roll number** `27`: a whole number that may be counted or sorted, so `int`.
3. **Phone number** `"9841234567"`: digits, but you never do arithmetic with it, and landline numbers start with 0. Use `str`.
4. **Percentage** `78.6`: it has a decimal point, so `float`.
5. **Fees paid**: only yes or no, so `bool` (`True` or `False`).
6. **Scholarship** not decided yet: `None` until it is known.

Rule of thumb: if you will not do arithmetic with it, text is often safest.
:::

::: try
A momo order has the item ("Buff momo"), plates (2), price per plate (Rs 150.0), takeaway (yes) and a discount code not yet given. Step 1: the item is text, so `str`. Choose a type for the other four, and write each as a Python literal.
:::

::: misconception
"`25` and `"25"` are the same." It is tempting because both show 25 on the screen. But `25` is an `int` and `"25"` is a `str`: `25 + 1` gives `26`, while `"25" + 1` gives a TypeError. When unsure, check with `type()`.
:::

::: keyidea
Every value in Python has a type (`int`, `float`, `complex`, `bool`, `str`, `None` and more), and `type()` tells you which one it is.
:::

::: check
1. Give the type of each: `-40`, `40.0`, `"40"`, `False`, `None`, `2 + 0j`.
2. Explain why `0.1 + 0.2` does not show exactly `0.3`.
3. Which word describes a list, and which a string: mutable or immutable? What error do you get if you change one character of a string?
:::

## 2.3 Tokens
When you read "Ram ate 3 plates of momo.", you see words, a number and a full stop, not single letters. Python reads code the same way: before it can understand `total = price * 3`, it cuts the line into meaningful pieces. What are they?

::: definition
A **token** is the smallest meaningful unit of a Python program, such as a name, a number or a symbol. Python has five kinds of tokens: **keywords**, **identifiers**, **literals**, **operators** and **delimiters**.

**Lexical analysis** is the first step of compiling, in which Python reads the characters of your code and groups them into tokens.
:::

In plain words: tokens are Python's "words and punctuation". Spaces and comments only separate tokens; they are not tokens. But the end of a line and the indentation at its start do count: Python makes special NEWLINE and INDENT/DEDENT tokens for them (indentation returns in Unit 4).

```mermaid
%% caption: Figure 2.4 — The five kinds of tokens
flowchart TD
  A[Token] --> B["Keyword: if, True"]
  A --> C["Identifier: price"]
  A --> D["Literal: 180, 'momo'"]
  A --> E["Operator: + * =="]
  A --> F["Delimiter: ( ) , ="]
```

### Keywords
A **keyword** (reserved word) has a fixed meaning in Python and cannot be used as a name. The `keyword` module lists them:

```python
>>> import keyword
>>> len(keyword.kwlist)
35
>>> keyword.iskeyword("while")
True
>>> keyword.iskeyword("momo")
False
```

`len()` counts the items in a list. On Python 3.12 (used for these notes), `keyword.kwlist` contains these 35 keywords:

| | | | | | | |
|---|---|---|---|---|---|---|
| `False` | `None` | `True` | `and` | `as` | `assert` | `async` |
| `await` | `break` | `class` | `continue` | `def` | `del` | `elif` |
| `else` | `except` | `finally` | `for` | `from` | `global` | `if` |
| `import` | `in` | `is` | `lambda` | `nonlocal` | `not` | `or` |
| `pass` | `raise` | `return` | `try` | `while` | `with` | `yield` |

Only `False`, `None` and `True` start with a capital letter. Python 3.12 also has four **soft keywords** (`match`, `case`, `type`, `_`), which act as keywords only in special places; see `keyword.softkwlist`. Newer versions may add soft keywords: Python 3.15 (October 2026) adds a fifth soft keyword, `lazy`, for lazy imports. So check `keyword.kwlist` and `keyword.softkwlist` on your own Python.

### Identifiers

::: definition
An **identifier** is a name that the programmer chooses for a variable, function or other item, such as `price`, `total_bill` or `_count`.
:::

Rules (break one and you get a SyntaxError):

1. Use only letters, digits and the underscore `_`.
2. Do not start with a digit.
3. Do not use a keyword.
4. Do not use spaces or special symbols such as `-`, `$`, `@`, `.`.
5. Any length is allowed; case matters (`marks` and `Marks` differ).

Here are three broken names:

```python
>>> 2nd_year = 5
  File "<stdin>", line 1
    2nd_year = 5
    ^
SyntaxError: invalid decimal literal
>>> my-name = "Sita"
  File "<stdin>", line 1
    my-name = "Sita"
    ^^^^^^^
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
>>> class = "BCT"
  File "<stdin>", line 1
    class = "BCT"
          ^
SyntaxError: invalid syntax
```

`2nd_year` starts with a digit; `my-name` reads as "my minus name"; `class` is a keyword.

Programmers also follow **conventions** (agreed good habits) from **PEP 8** (Python Enhancement Proposal 8), Python's official style guide: small letters with underscores for variables (`total_bill`), capitals for values that never change (`VAT_RATE = 13`), and meaningful names (`price`, not `p`).

### Literals

::: definition
A **literal** is a fixed value written directly in the code, such as `180`, `3.5`, `"momo"`, `True` or `None`.
:::

| Kind of literal | Examples |
|---|---|
| Integer | `25`, `0b1010` (binary), `0o17` (octal), `0xFF` (hexadecimal), `1_000_000` |
| Floating-point | `180.5`, `.5`, `1.5e3` |
| Imaginary (complex) | `4j`, `2.5j` |
| String | `"momo"`, `'momo'`, `"""two lines"""` |
| Boolean | `True`, `False` |
| Special | `None` |

```python
>>> 0b1010
10
>>> 0xFF
255
>>> 1_000_000
1000000
```

Binary is base 2 (digits 0 and 1), octal base 8 (digits 0 to 7) and hexadecimal base 16 (digits 0 to 9 and A to F). Python always shows numbers in decimal. The `_` in `1_000_000` is only for readability.

### Operators and delimiters
An **operator** is a symbol that does an action on values, such as `+` or `==` (is equal to). A **delimiter** (or **punctuator**) is a symbol that separates or groups parts of the code.

| Token | Examples | Unit |
|---|---|---|
| Arithmetic operators | `+  -  *  /  //  %  **` | Unit 3 |
| Comparison operators | `==  !=  <  >  <=  >=` | Unit 3 |
| Bitwise operators | `&  ^  ~  <<  >>` and the vertical bar | Unit 3 |
| Delimiters | `( )  [ ]  { }  ,  :  .  ;  =  +=  -=` | throughout |

The official grammar counts `=`, `+=` and `-=` as delimiters; many textbooks call them "assignment operators". The keywords `and`, `or`, `not`, `in`, `is` also act as operators.

::: {.example title="Breaking a statement into tokens"}
Split `discount = price * 0.1` into tokens and name each kind.

1. **Read left to right**, cutting at spaces and symbols.
2. `discount`: a name chosen by the programmer, so an **identifier**.
3. `=`: assigns a value, so a **delimiter** (an assignment operator in many textbooks).
4. `price`: another **identifier**.
5. `*`: multiplication, an **operator**.
6. `0.1`: a fixed number, a floating-point **literal**.
7. **Count:** 5 tokens, plus the invisible NEWLINE token at the end. The spaces are not tokens.
:::

::: try
Split `print("Momo", plates * 180)` into tokens. Step 1: `print` is a name, so an identifier (it is not a keyword). Step 2: `(` is a delimiter. Continue, name the kind of every token, and count them.
:::

| Kind | What it is | Can you choose it? | Examples |
|---|---|---|---|
| Keyword | word with fixed meaning | no, fixed by Python | `if`, `while`, `True` |
| Identifier | name for a variable or function | yes, following the rules | `price`, `_count` |
| Literal | fixed value in the code | yes, any valid value | `180`, `"momo"` |
| Operator | symbol for an action | no | `+`, `==` |
| Delimiter | symbol that separates or groups | no | `(`, `,`, `=` |

::: misconception
"`print` is a keyword." It is tempting because you use it all the time. But `print` is not in `keyword.kwlist`; it is a built-in function name, an identifier. So `print = 5` is allowed, and afterwards `print("Hi")` fails because the name now means 5. Never reuse built-in names such as `print`, `input`, `type` or `str`.
:::

::: keyidea
Python reads code as tokens (keywords, identifiers, literals, operators and delimiters), and an identifier must use only letters, digits and `_`, must not start with a digit and must not be a keyword.
:::

::: check
1. Which of these are valid identifiers? `_total`, `2go`, `roll_no`, `for`, `first name`, `Price1`. Give a reason for each invalid one.
2. Count and classify the tokens in `area = 12.5 * width`.
3. Explain why `True` is both a keyword and a literal.
:::

## 2.4 Variables
Unit 1's bill program wrote `plates = 3`. What did that line create?

::: definition
A **variable** is a name (an identifier) that refers to a value stored in the computer's memory. In Python, a variable is created the first time you assign a value to it.

A **reference** is the link from a name to the object it refers to.
:::

In plain words: a variable is a name tag tied to a value.

### Creating and using a variable
You create a variable with `=`, without declaring its type as in C or Java (Unit 1, topic 1.6):

```python
>>> plates = 3
>>> price = 180
>>> plates * price
540
>>> Plates
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'Plates' is not defined. Did you mean: 'plates'?
```

A name with no value gives a **NameError**; here, the capital `P` is the cause.

### Names point to objects

```mermaid
%% caption: Figure 2.5 — Variables are names that refer to objects
flowchart LR
  A[plates] --> X((3))
  B[price] --> Y((180))
  C[item] --> Z(("'momo'"))
```

In Figure 2.5 each name has an arrow (a reference) to an object. The *object* has the type, so a name can later point to an object of another type. This is **dynamic typing**:

```python
>>> item = "momo"
>>> type(item)
<class 'str'>
>>> item = 180
>>> type(item)
<class 'int'>
```

Only the arrow moves. Python frees unused objects automatically.

### Two names, one value
```python
>>> a = 10
>>> b = a
>>> a = 20
>>> a
20
>>> b
10
```

`b = a` makes `b` point to the same object, 10. Then `a = 20` moves only `a`'s arrow, so `b` still points to 10.

::: {.example title="Tracking a hostel student's balance"}
Ramesh puts Rs 2000 in his hostel canteen account. He spends Rs 450 on Monday and Rs 380 on Tuesday. Use one variable to track his balance.

```python
# balance.py - one variable, updated step by step
balance = 2000
print("Start:", balance)
balance = balance - 450
print("After Monday:", balance)
balance = balance - 380
print("After Tuesday:", balance)
```

Output:

```text
Start: 2000
After Monday: 1550
After Tuesday: 1170
```

1. **Line 2** creates `balance` and points it to 2000.
2. **Line 4** first calculates the right side with the *current* value: 2000 − 450 = 1550. Then it moves `balance` to 1550.
3. **Line 6** does the same: 1550 − 380 = 1170.
:::

::: misconception
"`balance = balance - 450` is impossible, because a number cannot equal itself minus 450." It is tempting because `=` means "equals" in mathematics. In Python, `=` means "calculate the right side, then make the name on the left refer to the result". The test for equality is `==` (Unit 3).
:::

::: keyidea
A variable is a name that refers to an object in memory; assignment creates it or moves it to a new object, and the type belongs to the object, not to the name.
:::

::: check
1. After `x = 5`, `y = x`, `x = 8`, what are `x` and `y`? Explain using the idea of references.
2. What error do you get if you use a variable before assigning it, and why might `Price` cause it when `price` exists?
3. Explain what "dynamic typing" means, using `item = "momo"` followed by `item = 180`.
:::

## 2.5 Assignment of values to variables
Two friends want to swap seats, but neither can sit until the other stands up. Swapping two values in a program has the same problem. How does Python solve it?

::: definition
An **assignment statement** gives a value to one or more variables. Its general form is `name = expression`. Python first evaluates (calculates) the **expression** on the right, then **binds** (connects) the name on the left to the result.
:::


### Simple assignment
`plates = 3` is a **simple assignment**. The left side must be something that can receive a value: usually a name (later also an item such as `marks[0]`). A literal cannot: `3 = plates` is a SyntaxError.

### Multiple assignment
**Multiple assignment** gives values to several names in one statement, matched by position:

```python
>>> item, plates, price = "momo", 3, 180.5
>>> item
'momo'
>>> plates
3
>>> price
180.5
>>> a, b = 1, 2, 3
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: too many values to unpack (expected 2)
```

The counts must match, or Python gives a **ValueError**: a value of the right type with unsuitable content (here, the wrong count).

### Chained assignment
**Chained assignment** gives the same value to several names:

```python
>>> total = discount = tax = 0
>>> total, discount, tax
(0, 0, 0)
```

All three names point to the object `0`. Names written with commas make a tuple, so Python shows round brackets.

### Swapping two values
**Swapping** means exchanging the values of two variables. Most languages need a third, **temporary** variable, just as one friend must stand up first:

```python
# swap_temp.py - swap using a temporary variable
a = 5
b = 9
temp = a    # keep a copy of a
a = b       # a gets 9
b = temp    # b gets the old a, 5
print(a, b)
```

```text
9 5
```

Python has a shorter way, using multiple assignment:

```python
>>> a = 5
>>> b = 9
>>> a, b = b, a
>>> a, b
(9, 5)
```

Python evaluates the *whole* right side first: `b, a` becomes the pair (9, 5). Only then are the names on the left given these values.

```mermaid
%% caption: Figure 2.6 — How a, b = b, a works
flowchart LR
  A["Start: a=5, b=9"] --> B["Evaluate right: (9, 5)"]
  B --> C["Assign: a=9, b=5"]
```

| Form | Example | Effect |
|---|---|---|
| Simple | `x = 10` | one name, one value |
| Multiple | `x, y = 10, 20` | values matched by position |
| Chained | `x = y = 0` | same value to every name |
| Swap | `x, y = y, x` | exchanges the two values |

You will meet shortcuts such as `balance -= 450` (the compound assignment) in Unit 3.

::: {.interactive file="names-and-values.html"}
Choose "A swap that goes wrong": `a = 5`, `b = 9`, then `a = b` and `b = a`. Before you press Step, write down the final values of `a` and `b`. Then run it, and find the step where one of the two values is lost.
:::

::: {.example title="Swapping two shelf prices"}
A shopkeeper typed tea as Rs 120 and coffee as Rs 30; it should be the other way round. Fix it with one swap.

```python
# shelf.py - fix two prices typed the wrong way round
tea, coffee = 120, 30
print("Before: tea =", tea, "coffee =", coffee)
tea, coffee = coffee, tea
print("After:  tea =", tea, "coffee =", coffee)
```

```text
Before: tea = 120 coffee = 30
After:  tea = 30 coffee = 120
```

1. **Line 2** uses multiple assignment: `tea` gets 120 and `coffee` gets 30.
2. **Line 4** evaluates the right side first: `coffee, tea` is (30, 120).
3. Then `tea` gets 30 and `coffee` gets 120, with no temporary variable.
:::

::: try
Three students sit in a row: `left, middle, right = "Asha", "Bikash", "Chandra"`. Everyone moves one seat left; the far-left student moves to the far right. Step 1: the new `left` is the old `middle`. Write one statement for all three moves, and give the new values.
:::

::: misconception
"In `x = y = 0`, Python compares `x` with `y`." It is tempting to read it like algebra. But there is no comparison: 0 is assigned to both names. Changing `x` later (`x = 5`) does not change `y`.
:::

::: keyidea
Assignment evaluates the right side first and then binds the names; this is why `a, b = b, a` swaps two values safely in one line.
:::

::: check
1. What goes wrong if you swap with `a = b` followed by `b = a`? Use `a = 5`, `b = 9` to explain.
2. What does `x, y, z = 4, 5` do, and why?
3. After `p = q = 100` and then `q = 200`, what is `p`? Explain.
:::

## 2.6 The input() function
The momo bill still has 3 plates fixed in the code. How can the program ask the customer, and use whatever number is typed?

::: definition
`input(prompt)` is a built-in function that shows the text `prompt`, waits for the user to type and press Enter, and returns what was typed **as a string (`str`)**.

A **prompt** is a message that tells the user what to type.
:::

In plain words: `input()` always gives you text, even when the user types digits.

```mermaid
%% caption: Figure 2.7 — From keyboard to number
flowchart LR
  A[User types 3] --> B["input() returns '3'"]
  B --> C["int() makes 3"]
  C --> D[Use in calculation]
```

### input() always returns a string
A **sample run** shows the screen while a program runs: the prompt, what the user typed (here, 19), then the output.

```python
# age.py - input() returns text
age = input("Your age: ")
print(type(age))
print("Next year you will be", age + 1)
```

```text
Your age: 19
<class 'str'>
Traceback (most recent call last):
  File ".../age.py", line 4, in <module>
    print("Next year you will be", age + 1)
                                   ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

(Python shows your file's full folder path where these notes show `...`.) `age` holds the string `"19"`. Python cannot **concatenate** (join end to end) text and a number, so line 4 fails with a TypeError. With a string and an int, `*` does not fail: it **repeats** the text. This is another reason to convert input first:

```python
>>> "7" * 2
'77'
>>> int("7") * 2
14
```

### Converting with int(), float() and str()
**Type conversion** (or **type casting**) means making a value of one type from a value of another type. `int()` makes a whole number, `float()` a decimal number and `str()` text:

```python
>>> int("25") + 1
26
>>> int(12.9)
12
>>> float("12.5")
12.5
>>> int(" 25 ")
25
>>> str(540) + " rupees"
'540 rupees'
```

`int()` of a float removes the decimal part; it does not round. Spaces around the digits are ignored.

### When conversion fails: ValueError
If the text does not look like a number of that type, the conversion raises a ValueError:

```python
>>> int("twenty")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: 'twenty'
>>> int("12.5")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '12.5'
>>> int(float("12.5"))
12
```

"Base 10" means ordinary decimal numbers. `"12.5"` is a valid float but not a valid int, so use `float()` first. For now, the program simply stops; run it again and type a valid number. (Unit 7 introduces `try`/`except`, a way to catch such errors.)

::: {.example title="A momo bill for any order"}
Ask for the number of plates and the price per plate, then print the bill.

1. **Plates are whole numbers**, so convert with `int()`.
2. **Prices can have paisa** (Rs 180.50), so convert with `float()`.
3. **Calculate** the total, then print it.

```python
# momo_bill.py - bill for any number of plates
plates = int(input("Number of plates: "))
price = float(input("Price per plate (Rs): "))
total = plates * price
print("Total bill: Rs", total)
```

Sample run:

```text
Number of plates: 3
Price per plate (Rs): 180.50
Total bill: Rs 541.5
```

4. **Check:** 3 × 180.50 = 541.50. Python shows `541.5`, because a float keeps no zero at the end; topic 2.7 shows how to print `541.50`.
5. **Test bad input.** If a customer types `two`, the program stops:

```text
Number of plates: two
Traceback (most recent call last):
  File ".../momo_bill.py", line 2, in <module>
    plates = int(input("Number of plates: "))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'two'
```

The last line names the error and the bad text.
:::

::: try
Write `room_area.py`, which asks for the length and breadth of a room in feet and prints the area in square feet. Step 1: lengths can have decimals, so the first line is `length = float(input("Length (ft): "))`. Finish the program. What does it print when the user types 12.5 and 10?
:::

::: misconception
"If the user types a number, `input()` gives a number." It is tempting because you see digits. But `input()` *always* returns a `str`; convert it before doing arithmetic.
:::

::: keyidea
`input()` always returns a string, so wrap it in `int()` or `float()` for numbers, and expect a ValueError when the text is not a valid number.
:::

::: check
1. A program runs `n = input("n: ")` and the user types `7`. What are the value and type of `n`? What is `n * 2`?
2. Which conversion would you use for (a) the number of students in a class (b) a temperature such as 23.5 °C? Why?
3. Explain why `int("12.5")` fails but `int(12.5)` works.
:::

## 2.7 print() function
`Total bill: Rs 541.5` looks careless. A real receipt shows `Rs 541.50` and a date like `2026-11-27`. How do you control exactly what `print()` shows?

::: definition
`print()` is a built-in function that shows one or more values on the screen. Its main form is `print(value1, value2, ..., sep=" ", end="\n")`.

`sep` (separator) is the text *between* values, a space by default. `end` is the text *after* the last value, a newline (`"\n"`) by default.

A **keyword argument** is an extra input given to a function by name, such as `sep="-"`.
:::


```mermaid
%% caption: Figure 2.8 — What print() does
flowchart LR
  A[Values] --> B[Convert each to text]
  B --> C[Join with sep]
  C --> D[Add end]
  D --> E[Screen]
```

### Several values, sep and end

```python
# print_demo.py - sep and end
print("Ram", "Sita", "Hari")
print("Ram", "Sita", "Hari", sep=", ")
print(2026, 11, 27, sep="-")
print("Loading", end="...")
print("done")
print()
print("Kathmandu", "Pokhara", sep=" -> ", end="!\n")
```

```text
Ram Sita Hari
Ram, Sita, Hari
2026-11-27
Loading...done

Kathmandu -> Pokhara!
```

`end="..."` replaced the newline, so `done` continued on the same line. `print()` alone prints an empty line. Numbers are turned into text automatically, so you can mix them with strings.

### Escape sequences
An **escape sequence** is a backslash `\` plus a character, used in a string for a character that is hard to type:

| Escape sequence | Meaning |
|---|---|
| `\n` | newline |
| `\t` | tab (jump to the next column stop) |
| `\\` | one backslash |
| `\'` and `\"` | a quote inside a string |

```python
>>> print("Line 1\nLine 2")
Line 1
Line 2
```

### f-strings
An **f-string** (formatted string literal) has the letter `f` before the opening quote. Inside it, each expression in curly brackets `{ }` is replaced by its value.

```python
>>> name = "Hari"
>>> total = 541.5
>>> f"{name} pays Rs {total}"
'Hari pays Rs 541.5'
>>> f"{name} pays Rs {total:.2f}"
'Hari pays Rs 541.50'
>>> f"3 plates cost Rs {3 * 180}"
'3 plates cost Rs 540'
>>> f"{22 / 7:.3f}"
'3.143'
```

After a colon you can add a **format specification**: `.2f` means "a float with 2 digits after the decimal point". The value is rounded: 22/7 = 3.142857… becomes `3.143`.

### The format() method and function
A **method** is a function that belongs to a value and is called with a dot, like `"Kathmandu".upper()` in Unit 1. Before f-strings (Python 3.6), programmers used the string method `format()`, still common in books. Each `{}` is filled by the next value:

```python
>>> "{} plates of {} cost Rs {}".format(3, "momo", 540)
'3 plates of momo cost Rs 540'
>>> "Rs {:.2f}".format(541.5)
'Rs 541.50'
>>> format(541.5, ".2f")
'541.50'
```

The built-in `format(value, spec)` formats one value the same way.

| Way to show `Total: Rs 541.50` | Code |
|---|---|
| Commas in `print()` | `print("Total: Rs", format(total, ".2f"))` |
| f-string | `print(f"Total: Rs {total:.2f}")` |
| `format()` method | `print("Total: Rs {:.2f}".format(total))` |

f-strings are the easiest to read, so prefer them.

::: {.example title="Printing a canteen receipt"}
Print a neat receipt for 3 plates of chicken momo at Rs 180.50, dated 27 November 2026.

```python
# receipt.py - a neat canteen receipt
item = "Chicken momo"
plates = 3
price = 180.50
total = plates * price
print("===== College Canteen =====")
print("Date: ", end="")
print(2026, 11, 27, sep="-")
print(f"Item:   {item}")
print(f"Plates: {plates} x Rs {price:.2f}")
print(f"Total:  Rs {total:.2f}")
print("Thank you!", "Visit again.", sep="\n")
```

```text
===== College Canteen =====
Date: 2026-11-27
Item:   Chicken momo
Plates: 3 x Rs 180.50
Total:  Rs 541.50
Thank you!
Visit again.
```

1. **`end=""`** stops the newline after `Date: `, so the date follows on the same line.
2. **`sep="-"`** joins year, month and day with dashes.
3. **`.2f`** in the f-strings always shows two digits of paisa.
4. **`sep="\n"`** puts each value on its own line.
:::

::: try
With `h = 6` and `m = 5`, print `Departure 6:5`. Step 1: `print("Departure", end=" ")`. Next, print `h` and `m` joined by `":"` using `sep`. Then, from `fare = 850`, print `Fare: Rs 850.00` with an f-string.
:::

::: misconception
"`print("Total: " + 540)` should work." It is tempting because `print("Total:", 540)` works. But `+` cannot join a string and an int: TypeError. With commas, `print()` converts each value itself. Use a comma, an f-string or `str(540)`.
:::

::: keyidea
`print()` joins values with `sep` (default space) and ends with `end` (default newline); f-strings such as `f"Rs {total:.2f}"` give the neatest control over the output.
:::

::: check
1. Predict the exact output of `print("A", "B", sep="")` followed by `print("C", end="*")` and `print("D")`.
2. Write an f-string that shows the value of `percent = 78.456` as `78.46%`.
3. Why does `print("Rs", 540)` work while `print("Rs " + 540)` fails?
:::

## 2.8 The eval() function
A student wants a calculator: the user types `3 * 180 + 2 * 120` and gets 780. But `input()` gives text, and `int()` cannot read that text. Is there a function that *calculates* text?

::: definition
`eval(text)` is a built-in function that treats the string `text` as a Python **expression**, evaluates it, and returns the result.
:::

In plain words: `eval()` runs a string as Python code and gives you the answer.

```mermaid
%% caption: Figure 2.9 — What eval() does
flowchart LR
  A["Text: '2 + 3 * 4'"] --> B["eval()"]
  B --> C[Python evaluates it]
  C --> D["Value: 14"]
```

### What eval() can do

```python
>>> eval("2 + 3 * 4")
14
>>> eval("10 / 4")
2.5
>>> type(eval("25"))
<class 'int'>
>>> type(eval("2.5"))
<class 'float'>
>>> plates = 3
>>> eval("plates * 180")
540
>>> eval("x = 5")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 1
    x = 5
      ^
SyntaxError: invalid syntax
```

Multiplication comes before addition (Unit 3), so the first result is 14. The result's type depends on the text. `eval()` can use your variables, and accepts only an expression: `x = 5` is a statement, so it is a SyntaxError. Some older books read numbers with `eval(input())`, so the user may type `25` or `2.5`.

::: {.example title="A one-line calculator"}
1. **Read** the calculation as text with `input()`.
2. **Evaluate** it with `eval()`.
3. **Print** the result.

```python
# calc.py - a calculator for your own use only
expression = input("Enter a calculation: ")
result = eval(expression)
print("Result:", result)
```

Sample run:

```text
Enter a calculation: 3 * 180 + 2 * 120
Result: 780
```

Check: 3 × 180 = 540, 2 × 120 = 240, and 540 + 240 = 780.
:::

### Security warning: never eval() what a stranger types
`eval()` runs *any* Python expression, not only arithmetic. Here is the same `calc.py` with a different user:

```text
Enter a calculation: print("Your program is not safe!")
Your program is not safe!
Result: None
```

The user made your program run *their* code. This message is harmless, but a short expression could also read or delete your files.

Simple rules:

1. **Never** use `eval()` on text from users you do not trust: web forms, messages, other people's files.
2. To read a number, use `int(input())` or `float(input())`. They accept only numbers.
3. To read a list or other literal from text, use the standard library's safe `ast.literal_eval()`, which accepts only literals and never runs code.

| Function | Accepts | Result for `"25"` | Result for `"2 + 3"` | Safe with any user? |
|---|---|---|---|---|
| `int()` | whole-number text | `25` | ValueError | yes |
| `float()` | number text | `25.0` | ValueError | yes |
| `eval()` | any expression | `25` | `5` | **no** |

::: try
Predict the value and type returned by (a) `eval("100 - 15 * 2")` (b) `eval("7 / 2")` (c) `eval("'momo'")`. Step 1: in (a), multiplication comes first: 15 × 2 = 30. Finish all three.
:::

::: misconception
"`eval(input())` is a better `int(input())`, because it accepts more." It is tempting because it reads both 25 and 2.5. But "accepts more" is the danger: it also accepts code. `int()` and `float()` are safer and clearer.
:::

::: keyidea
`eval()` evaluates a string as a Python expression; it is handy for your own experiments but must never be used on text from untrusted users.
:::

::: check
1. What does `eval("4 * 25")` return, and what is its type?
2. Your friend's quiz program in the college lab, which every student uses, reads each answer with `eval(input())`. Explain the danger in two sentences, and suggest a fix.
3. Why does `eval("total = 500")` give a SyntaxError?
:::

## Connections
This unit used Unit 1 directly: the `>>>` prompt (which shows strings with quotes), scripts (which need `print()`), and `type()` and dynamic typing (topic 1.6). Tokens also explain Unit 1's SyntaxErrors: the compiler first cuts code into tokens, and a bad token stops it before any line runs.

Unit 3 (Operators) builds on tokens and types: `//`, `**`, comparisons that give `bool` values, and compound assignments such as `balance -= 450`. Unit 4 adds decisions and loops, and Unit 7 shows a first way to catch errors with `try`/`except`. Lists, tuples, sets and dictionaries are taught in Units 5 and 6.

In industry, careless conversion and unsafe `eval()` cause real bugs and security holes.

## Summary
- Python's character set is Unicode; capital and small letters are different.
- The core data types are `int`, `float`, `complex`, `bool`, `str` and `NoneType`; `type()` shows a value's type.
- Lists, sets and dicts are mutable; numbers, strings and tuples are immutable.
- A token is a keyword, identifier, literal, operator or delimiter. Python 3.12 has 35 keywords; check `keyword.kwlist` on your own Python.
- An identifier uses letters, digits and `_`, does not start with a digit and is not a keyword.
- A variable is a name that refers to an object; the type belongs to the object, not the name.
- Assignment evaluates the right side first; Python supports multiple assignment (`a, b = 1, 2`), chained assignment (`a = b = 0`) and swapping (`a, b = b, a`).
- `input()` always returns a `str`; convert with `int()` or `float()`, which raise a ValueError for invalid text.
- `print()` joins values with `sep` and ends with `end`; f-strings like `f"{total:.2f}"` format output.
- `eval()` evaluates a string as an expression; never use it on untrusted input.

## Key terms
| Term | Meaning |
|---|---|
| Character set | all the characters that may appear in a program |
| Unicode | a world standard giving every character of every language a number |
| Case-sensitive | treating capital and small letters as different |
| Object | a value stored in memory together with its type |
| Data type | a kind of value, which decides the possible values and actions |
| int | a whole number of any size |
| float | a number with a decimal point |
| complex | a number with a real and an imaginary part, written with `j` |
| bool | the type of `True` and `False` |
| str (string) | a sequence of characters (text) in quotes |
| None | the special value meaning "no value"; its type is `NoneType` |
| list, tuple, set, dict | collection types: changeable list, fixed tuple, unique set, key–value dictionary |
| Mutable | can be changed after creation |
| Immutable | cannot be changed after creation |
| TypeError | an error raised when an action is used on a type that does not support it |
| Token | the smallest meaningful unit of a program |
| Keyword | a reserved word with a fixed meaning, such as `if` |
| Identifier | a name chosen by the programmer |
| Literal | a fixed value written in the code, such as `180` or `"momo"` |
| Operator | a symbol that does an action on values, such as `+` |
| Delimiter (punctuator) | a symbol that separates or groups code, such as `(` or `,` |
| Variable | a name that refers to a value in memory |
| NameError | an error raised when a name has no value |
| Assignment statement | `name = expression`: evaluate the right, then bind the name |
| Multiple assignment | several names get values by position: `a, b = 1, 2` |
| Chained assignment | several names get one value: `a = b = 0` |
| ValueError | an error raised when a value has the right type but unsuitable content |
| Prompt | a message telling the user what to type |
| Type conversion (casting) | making a value of one type from a value of another |
| sep, end | `print()` options: text between values, and text after the last value |
| Keyword argument | an input given to a function by name, such as `sep="-"` |
| Escape sequence | `\` plus a character, such as `\n`, for a special character in a string |
| f-string | a string starting with `f` in which `{expression}` is replaced by its value |
| eval() | a function that evaluates a string as a Python expression |

## Practice questions

### Short answer
**Q1.** What is a token? Name the five kinds of tokens in Python. *[2 marks · Remember]*

**Q2.** State any four rules for naming an identifier in Python. *[2 marks · Remember]*

**Q3.** Which of these are valid identifiers: `_count`, `2nd_sem`, `total-marks`, `Roll_No`, `if`? Give a reason for each invalid one. *[2 marks · Apply]*

**Q4.** What is the character set of Python? Name its main groups with one example of each. *[2 marks · Remember]*

**Q5.** Differentiate between mutable and immutable data types with one example of each. *[2 marks · Understand]*

**Q6.** A program uses `marks = int(input("Marks: "))` and the user types `72.5`. What happens and why? How would you fix it? *[2 marks · Apply]*

**Q7.** Write the output of `print("Kathmandu", "Pokhara", sep=" -> ", end="!\n")`. *[2 marks · Apply]*

### Medium answer
**Q8.** Explain Python's core data types with an example of each, using `type()` to show the type. *[5 marks · Understand]*

**Q9.** Explain multiple assignment, chained assignment and swapping with examples. Why does `a, b = b, a` not need a temporary variable? *[5 marks · Apply]*

**Q10.** Write a program that reads a student's name and marks in three subjects (each out of 100), then prints the total and the percentage to two decimal places using an f-string. Show a sample run. *[5 marks · Apply]*

**Q11.** At the `>>>` prompt, `city = "Pokhara"` followed by `city` shows `'Pokhara'`, but `print(city)` shows `Pokhara`. In a script, the line `city` alone shows nothing. Explain all three behaviours. *[5 marks · Analyse]* *(links Unit 1)*

**Q12.** Explain `eval()` with two examples and their output. Why should `eval(input())` not be used in a program that other people use? Suggest a safer alternative. *[5 marks · Evaluate]*

### Long answer
**Q13.** What is a token? Explain each kind of token in Python with examples. Include the rules and conventions for identifiers, and explain how keywords differ from identifiers. *[10 marks · Understand]*

**Q14.** Explain the `input()` and `print()` functions in detail, including type conversion, `sep`, `end`, f-strings and `format()`. Write a program that reads the number of cups of tea and the price per cup and prints a neat bill. *[10 marks · Apply]*

### Application
**Q15.** Review a junior's billing script for the college shop computer, which anyone can use. *[10 marks · Evaluate]* *(links Unit 1)*

```python
class = input("Item: ")
qty = eval(input("Quantity: "))
price = input("Price: ")
total = qty * price
print("Total: " + total)
```

(a) Find every error or risk and explain the cause of each. (b) Write a corrected program and show a sample run for 4 notebooks at Rs 65.50. (c) The junior saved it as `bill.py` and asks how to run it from the terminal on Windows; tell them.

## Answers

### Before you start
1. Interactive mode automatically shows the value of every expression you type (the "Print" step of the REPL). Script mode does not show values automatically; you must use `print()`, for example `print(3 * 180)`.
2. `type()` tells you the type (kind) of a value: `int` means a whole number and `str` means text. The type belongs to the value, not to the variable name.
3. A SyntaxError means the code breaks Python's grammar rules. Python finds it before the program runs, while it compiles the source code to bytecode, so no line runs.

### 2.1 Python Character Set
1. 67. Letters A to Z have consecutive Unicode numbers, so C comes one after B.
2. Python is case-sensitive: `T` (84) and `t` (116) are different characters with different Unicode numbers, so `Total` and `total` are different identifiers.
3. Whitespace. The newline ends a line, so it tells Python where one statement ends.

### 2.2 Python Core Data Types
1. `-40`: `int`; `40.0`: `float`; `"40"`: `str`; `False`: `bool`; `None`: `NoneType`; `2 + 0j`: `complex`.
2. Floats are stored in binary, and decimal fractions such as 0.1 and 0.2 cannot be stored exactly in binary. The small storage errors add up, so the result is 0.30000000000000004.
3. The list is mutable and the string is immutable. Changing a character, such as `city[0] = "P"`, gives `TypeError: 'str' object does not support item assignment`.

**Your turn:** item `"Buff momo"` → `str`; plates `2` → `int`; price `150.0` → `float`; takeaway `True` → `bool`; discount code not given → `None`.

### 2.3 Tokens
1. Valid: `_total`, `roll_no`, `Price1`. Invalid: `2go` starts with a digit; `for` is a keyword; `first name` contains a space.
2. Five tokens: `area` (identifier), `=` (delimiter / assignment operator), `12.5` (float literal), `*` (operator), `width` (identifier).
3. `True` is in `keyword.kwlist`, so it is a reserved word you cannot use as a name. It is also a fixed value written directly in code (a Boolean literal).

**Your turn:** `print` identifier; `(` delimiter; `"Momo"` string literal; `,` delimiter; `plates` identifier; `*` operator; `180` integer literal; `)` delimiter. Total: 8 tokens.

### 2.4 Variables
1. `x` is 8 and `y` is 5. `y = x` made `y` refer to the same object as `x` (the 5). `x = 8` moved only `x`'s reference to a new object; `y` still refers to 5.
2. A NameError ("name ... is not defined"). Python is case-sensitive, so `Price` is a different name from `price`; if only `price` was assigned, `Price` has no value.
3. Dynamic typing means the type belongs to the value, not the name. After `item = "momo"`, `item` refers to a `str`; after `item = 180`, the same name refers to an `int`. No declaration is needed.

### 2.5 Assignment of values to variables
1. After `a = b`, both are 9 and the 5 is lost. Then `b = a` sets `b` to 9 again. Result: `a = 9`, `b = 9`, not swapped.
2. It raises `ValueError: not enough values to unpack (expected 3, got 2)`, because there are three names but only two values.
3. `p` is still 100. `p = q = 100` makes both names refer to 100. `q = 200` moves only `q`'s reference.

**Your turn:** `left, middle, right = middle, right, left`. New values: `left` is `"Bikash"`, `middle` is `"Chandra"`, `right` is `"Asha"`.

```python
>>> left, middle, right = "Asha", "Bikash", "Chandra"
>>> left, middle, right = middle, right, left
>>> left, middle, right
('Bikash', 'Chandra', 'Asha')
```

### 2.6 The input() function
1. `n` is the string `"7"` (type `str`). `n * 2` gives `'77'`: for strings, `*` repeats the text; it does not multiply the number.
2. (a) `int()`, because the number of students is a whole number. (b) `float()`, because a temperature can have a decimal part.
3. `int("12.5")` must read text, and the text `"12.5"` is not a valid whole number, so it gives a ValueError. `int(12.5)` receives a float (a number) and simply removes the decimal part, giving 12.

**Your turn:**

```python
# room_area.py - area of a room in square feet
length = float(input("Length (ft): "))
breadth = float(input("Breadth (ft): "))
area = length * breadth
print("Area:", area, "sq ft")
```

```text
Length (ft): 12.5
Breadth (ft): 10
Area: 125.0 sq ft
```

### 2.7 print() function
1. The output is:

```text
AB
C*D
```

`sep=""` joins A and B with nothing. `end="*"` puts `*` after C instead of a newline, so D follows on the same line.

2. `f"{percent:.2f}%"` gives `78.46%` (78.456 is rounded to 2 decimal places).
3. With a comma, `print()` converts each value to text itself and joins them with a space. With `+`, Python must first add `"Rs "` and `540`, but `+` cannot join a `str` and an `int`, so it raises a TypeError.

**Your turn:**

```python
# departure.py - sep, end and an f-string
h = 6
m = 5
fare = 850
print("Departure", end=" ")
print(h, m, sep=":")
print(f"Fare: Rs {fare:.2f}")
```

```text
Departure 6:5
Fare: Rs 850.00
```

### 2.8 The eval() function
1. It returns `100`, of type `int`.
2. `eval()` runs any Python expression the user types, not only an answer, so a student could make the lab computer run code that reads or deletes files. Fix: read answers as plain text with `input()`, or as numbers with `int()` / `float()`, and never pass them to `eval()`.
3. `eval()` accepts only an expression. `total = 500` is an assignment statement, not an expression, so it gives a SyntaxError.

**Your turn:** (a) `70`, `int` (30 first, then 100 − 30). (b) `3.5`, `float` (`/` always gives a float). (c) `'momo'`, `str` (the text contains a string literal).

### Practice questions
**Q1.** A token is the smallest meaningful unit of a Python program; Python groups characters into tokens before it can understand the code. The five kinds are keywords, identifiers, literals, operators and delimiters (punctuators).

**Q2.** Any four: (1) only letters, digits and underscore `_` are allowed; (2) it must not start with a digit; (3) it must not be a keyword; (4) no spaces or special symbols such as `-`, `$`, `@`; (5) it is case-sensitive (`marks` and `Marks` differ); (6) any length is allowed.

**Q3.** Valid: `_count` (starts with underscore) and `Roll_No` (letters and underscore). Invalid: `2nd_sem` starts with a digit; `total-marks` contains `-`, which Python reads as minus; `if` is a keyword.

**Q4.** The character set is the set of all characters that may appear in a Python program; Python 3 uses Unicode. Main groups: letters (`A`, `z`), digits (`7`), special symbols (`+`, `#`, `_`), whitespace (space, tab, newline) and other Unicode characters (`क`), mostly used inside strings.

**Q5.** A mutable type can be changed after its object is created, for example a list: after `marks = [70, 85]`, `marks[0] = 75` changes it. An immutable type cannot be changed, for example a string: `city[0] = "P"` gives a TypeError.

**Q6.** The program stops with `ValueError: invalid literal for int() with base 10: '72.5'`. `input()` returns the string `"72.5"`, and `int()` accepts only text that is a whole number. Fix: use `float(input("Marks: "))`.

**Q7.** `Kathmandu -> Pokhara!` (the two values are joined by ` -> `, and `!` plus a newline is printed at the end).

**Q8.** Marking points:

- Data type defined; every value is an object with a type, and `type()` shows it (1)
- Numbers: `int` (whole, any size, `type(25)` → `<class 'int'>`), `float` (decimal point, `180.5`), `complex` (`3 + 4j`, real and imaginary parts) (2)
- `bool` (`True`/`False`, a kind of int) and `str` (text in quotes, `"Hari"`) (1)
- `None` (no value, `NoneType`), with brief mention of list/tuple/set/dict (1)

Model answer: A data type is a kind of value; it decides which values are possible and which actions work on them. Every value in Python is an object with a type, and `type(x)` shows it.

`int` holds whole numbers of any size: `type(25)` gives `<class 'int'>`. `float` holds numbers with a decimal point: `type(180.5)` gives `<class 'float'>`; `1.5e3` means 1500.0. `complex` holds numbers with a real and an imaginary part, written with `j`: `type(3 + 4j)` gives `<class 'complex'>`, and `.real` and `.imag` give 3.0 and 4.0.

`bool` has only two values, `True` and `False`, used for yes/no answers: `type(True)` gives `<class 'bool'>`. `str` holds text in single, double or triple quotes: `type("Hari")` gives `<class 'str'>`. Note that `"25"` is a `str`, not an int. `None` means "no value"; `type(None)` gives `<class 'NoneType'>`.

Python also has collection types: list `[70, 85]`, tuple `(27.7, 85.3)`, set `{"red", "blue"}` and dict `{"tea": 30}`. Lists, sets and dicts are mutable; numbers, strings and tuples are immutable.

**Q9.** Marking points:

- Multiple assignment, values matched by position, example; count must match or ValueError (1.5)
- Chained assignment, one value to several names, example (1)
- Swapping with a temporary variable (1)
- Swapping with `a, b = b, a`, and the reason: the whole right side is evaluated first (1.5)

Model answer: In an assignment, Python evaluates the right side first and then binds the names on the left.

*Multiple assignment* gives values to several names in one statement, matched by position: `item, plates, price = "momo", 3, 180.5` makes `item` `"momo"`, `plates` 3 and `price` 180.5. The counts must match; `a, b = 1, 2, 3` gives `ValueError: too many values to unpack (expected 2)`.

*Chained assignment* gives one value to several names: `total = discount = tax = 0` sets all three to 0. Changing one name later, such as `total = 50`, does not change the others.

*Swapping* exchanges two values. The usual way uses a temporary variable: `temp = a`, `a = b`, `b = temp`. Without `temp`, `a = b` would overwrite `a`'s value before it was saved. Python allows `a, b = b, a`. With `a = 5` and `b = 9`, the right side `b, a` is evaluated first into the pair (9, 5); only then are `a` and `b` given 9 and 5. Because the old values are already saved in that pair, no temporary variable is needed.

**Q10.** Marking points:

- `input()` for the name; `float(input())` (or `int`) for each mark (1.5)
- Correct total and percentage (total ÷ 300 × 100) (1.5)
- f-string with `.2f` for the percentage (1)
- Correct sample run (1)

```python
# result.py - total and percentage of three subjects
name = input("Name: ")
m1 = float(input("Maths: "))
m2 = float(input("Physics: "))
m3 = float(input("Programming: "))
total = m1 + m2 + m3
percent = total / 300 * 100
print(f"{name}: total {total} out of 300")
print(f"Percentage: {percent:.2f}%")
```

Sample run:

```text
Name: Anita
Maths: 78
Physics: 66.5
Programming: 91
Anita: total 235.5 out of 300
Percentage: 78.50%
```

Check: 78 + 66.5 + 91 = 235.5, and 235.5 ÷ 300 × 100 = 78.5.

**Q11.** Marking points:

- At `>>>`, an expression's value is shown automatically in the form you would type it in code, so a str appears in quotes (2)
- `print()` shows only the characters of the string, without quotes (1.5)
- In script mode, values are not shown automatically, so a bare `city` shows nothing; use `print(city)` (1.5)

Model answer: `city = "Pokhara"` creates a variable `city` that refers to a `str` object. In interactive mode, when you type an expression such as `city`, the REPL evaluates it and prints its value automatically (Unit 1). It shows the value the way you would type it in code, so a string appears with quotes: `'Pokhara'`. The quotes tell you the value is a `str`, not a number or a name.

`print(city)` is different. `print()` shows the characters of the string for a human reader, so it shows `Pokhara` with no quotes. This is the form you want in a real program's output.

In script mode, Python does not print the value of an expression automatically; only interactive mode does that. The line `city` is evaluated but its value is thrown away, so nothing appears and there is no error. To see the value in a script, you must write `print(city)`.

**Q12.** Marking points:

- Definition: `eval(text)` evaluates a string as a Python expression and returns the result; only expressions, so `eval("x = 5")` is a SyntaxError (1)
- Two correct examples with output, e.g. `eval("2 + 3 * 4")` → `14`, `eval("10 / 4")` → `2.5`; result type depends on the text (1.5)
- Danger: it runs any expression the user types, so a user can run their own code, e.g. read or delete files (1.5)
- Safer alternative: `int(input())` / `float(input())` for numbers; `ast.literal_eval()` for literals; never `eval()` untrusted text (1)

Model answer: `eval(text)` is a built-in function that treats the string `text` as a Python expression, evaluates it and returns the result. For example, `eval("2 + 3 * 4")` returns `14`, because multiplication is done before addition, and `eval("10 / 4")` returns `2.5`. The type of the result depends on the text: `eval("25")` gives an int and `eval("2.5")` gives a float. It can also use variables: if `plates = 3`, then `eval("plates * 180")` gives `540`. It accepts only expressions, so `eval("x = 5")` gives a SyntaxError.

`eval(input())` is dangerous in a program that others use, because `eval()` runs *any* expression the user types, not only numbers. In `calc.py`, a user who typed `print("Your program is not safe!")` made the program run their own code. A harmful expression could read or delete files on the computer, so `eval()` gives the user the same power as the programmer.

Safer alternatives: to read a number, use `int(input())` or `float(input())`, which accept only numbers and give a ValueError for anything else. To read a list or other literal, use `ast.literal_eval()`, which accepts only literals and never runs code. Never pass text from untrusted users to `eval()`.

**Q13.** Marking points:

- Definition of token; lexical analysis; spaces and comments are not tokens (1)
- Keywords: reserved, fixed meaning, cannot be names, 35 in Python 3.12, examples, `keyword.kwlist`; soft keywords (2)
- Identifiers: definition, all five rules, examples of valid and invalid names, PEP 8 (Python Enhancement Proposal 8) conventions (3)
- Literals: integer (including `0b`, `0o`, `0x`), float, complex, string, Boolean, `None` (1.5)
- Operators and delimiters with examples; `=` counted as a delimiter in the grammar (1.5)
- Keyword vs identifier difference, e.g. `print` is an identifier (1)

Model answer: A token is the smallest meaningful unit of a Python program, like a word or punctuation mark in a sentence. In the first step of compiling, called lexical analysis, Python reads the characters of the code and groups them into tokens. Spaces and comments separate tokens but are not tokens. For example, `discount = price * 0.1` has five tokens. Python has five kinds of tokens.

*Keywords* are reserved words with a fixed meaning, such as `if`, `while`, `def`, `True`, `False` and `None`. They cannot be used as names. Python 3.12 has 35 keywords, listed in `keyword.kwlist`; only `True`, `False` and `None` start with a capital letter. It also has soft keywords such as `match` and `case`, which act as keywords only in special places.

*Identifiers* are names chosen by the programmer for variables and functions, such as `price`, `total_bill` and `_count`. The rules are: use only letters, digits and `_`; do not start with a digit; do not use a keyword; no spaces or symbols such as `-` or `$`; any length is allowed, and case matters, so `marks` and `Marks` are different. So `2nd_year`, `my-name`, `class` and `total$` are all invalid and give a SyntaxError. PEP 8 (Python Enhancement Proposal 8), Python's style guide, adds conventions: small letters with underscores for variables (`total_bill`), capitals for constants (`VAT_RATE`), and meaningful names.

*Literals* are fixed values written in code: integer literals (`25`, `0b1010` binary, `0o17` octal, `0xFF` hexadecimal, `1_000_000`), floating-point literals (`180.5`, `1.5e3`), imaginary literals (`4j`), string literals (`"momo"`, `'momo'`, `"""..."""`), Boolean literals (`True`, `False`) and the special literal `None`.

*Operators* are symbols that act on values: arithmetic (`+ - * / // % **`), comparison (`== != < > <= >=`) and bitwise (`& | ^ ~ << >>`). The keywords `and`, `or`, `not`, `in` and `is` also act as operators.

*Delimiters* (punctuators) separate or group code: `( ) [ ] { } , : . ;`. In the official grammar, `=` and `+=`, `-=` are delimiters, though many books call them assignment operators.

*Keywords vs identifiers:* a keyword's meaning is fixed by Python, and you cannot assign to it. An identifier is any name the programmer chooses. Built-in function names such as `print` and `input` are identifiers, not keywords. That is why `print = 5` is allowed, but it breaks `print()` afterwards, so you should avoid reusing such names.

**Q14.** Marking points:

- `input(prompt)`: shows the prompt, waits, always returns `str` (1.5)
- Conversion with `int()`, `float()`, `str()`; ValueError for invalid text (1.5)
- `print()`: several values, default `sep=" "` and `end="\n"`, with examples (2)
- f-strings with `{ }` and `.2f`; `format()` method / function (2)
- Correct program (2) and correct sample run (1)

Model answer: `input(prompt)` shows the prompt, waits until the user types something and presses Enter, and returns what was typed. It *always* returns a string. If the user types 19, the program receives `"19"`, and `"19" + 1` raises a TypeError. So numbers must be converted: `int()` makes a whole number (`int("25")` → 25) and `float()` makes a decimal number (`float("12.5")` → 12.5); `str()` converts the other way (`str(540)` → `'540'`). If the text is not a valid number, the conversion raises a ValueError, for example `int("twenty")` or `int("12.5")`. The usual pattern is `plates = int(input("Number of plates: "))`.

`print()` shows one or more values, separated by commas. It converts each value to text, joins them with `sep` (a space by default) and finishes with `end` (a newline by default). `print(2026, 11, 27, sep="-")` shows `2026-11-27`, and `print("Loading", end="...")` keeps the cursor on the same line. `print()` alone prints an empty line. Escape sequences such as `\n` (newline) can be used inside strings.

An f-string is a string with `f` before the quote; each `{expression}` inside it is replaced by its value. After a colon you can add a format specification: `f"Rs {total:.2f}"` shows two decimal places. The older `format()` method fills each `{}` in order: `"Rs {:.2f}".format(541.5)` gives `'Rs 541.50'`. The built-in `format(541.5, ".2f")` formats one value.

Program:

```python
# tea_bill.py - bill for cups of tea
cups = int(input("Cups of tea: "))
price = float(input("Price per cup (Rs): "))
total = cups * price
print("----- Tea Bill -----")
print("Cups:", cups)
print(f"Price: Rs {price:.2f}")
print(f"Total: Rs {total:.2f}")
print("Thank you!")
```

Sample run:

```text
Cups of tea: 4
Price per cup (Rs): 25
----- Tea Bill -----
Cups: 4
Price: Rs 25.00
Total: Rs 100.00
Thank you!
```

The cups are converted with `int()` because they are whole, and the price with `float()` because it may have paisa. The f-strings with `.2f` print money with two decimal places.

**Q15.** Marking points:

- (a) `class` is a keyword, so it cannot be an identifier: SyntaxError; rename to `item` (1.5)
- (a) `eval(input())` on a shared computer lets any user run code: security risk; use `int()` (2)
- (a) `price` is a `str` from `input()`; `qty * price` repeats the text instead of multiplying (or fails); use `float()` (1.5)
- (a) `"Total: " + total`: prints nonsense now, and a TypeError once `total` is a number (str + float); use an f-string or comma (1)
- (b) Correct program and correct sample run (Rs 262.00) (2.5)
- (c) Run with `python bill.py` or `py bill.py` in the folder of the file; output appears only through `print()` (1.5)

Model answer:

(a) *Line 1:* `class` is a keyword, and a keyword cannot be used as an identifier. Python's compiler stops with a SyntaxError before any line runs. Rename it to `item`.

*Line 2:* `eval(input())` evaluates anything the user types as a Python expression. On a shop computer that anyone can use, a user could type code instead of a quantity and make the program read or delete files. This is a security risk. A quantity is a whole number, so use `int(input(...))`, which accepts only numbers and gives a ValueError for anything else.

*Line 3:* `input()` always returns a string, so `price` is text such as `"65.50"`. In line 4, `qty * price` with an int and a string does not multiply the numbers: `*` repeats the text, giving `"65.5065.5065.5065.50"`. Convert with `float()`, because prices can have paisa.

*Line 5:* as written, `total` is text, so `"Total: " + total` prints the nonsense `Total: 65.5065.5065.5065.50`. Once `price` is fixed with `float()`, `total` becomes a float, and `"Total: " + total` raises a TypeError, because `+` cannot join a string and a number. Use a comma or an f-string; `f"{total:.2f}"` also shows two decimal places.

(b) Corrected program:

```python
# bill.py - college shop bill (safe version)
item = input("Item: ")
qty = int(input("Quantity: "))
price = float(input("Price: "))
total = qty * price
print(f"Total for {qty} {item}: Rs {total:.2f}")
```

Sample run:

```text
Item: notebooks
Quantity: 4
Price: 65.50
Total for 4 notebooks: Rs 262.00
```

Check: 4 × 65.50 = 262.00.

(c) Open Command Prompt in the folder where `bill.py` is saved, and type `python bill.py` (or `py bill.py`). This is script mode: the whole file runs, and only values passed to `print()` appear. Because the program uses `input()`, it waits for the user to type each value and press Enter.

## Further reading
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapters on Python basics (syntax, identifiers, keywords, variables and assignment) and on Python objects and numbers.
- Allen Downey, *Think Python* (Green Tea Press): Chapter 2 ("Variables, expressions and statements" in the 2nd edition), on values, types, variable names, keywords and assignment.
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapter on data types and expressions, including strings, numbers, input and output, and type conversion.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapters on Python basics: character set, tokens, data types, variables, `input()`, `print()` and `eval()`.
- The official documentation at docs.python.org: Language Reference, "Lexical analysis" (tokens, keywords, literals); Library Reference, "Built-in Types" and "Built-in Functions" (`input()`, `print()`, `eval()`, `int()`, `float()`); Tutorial, "Input and Output" (f-strings and `format()`).
