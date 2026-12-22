# Unit 5: Functions and Lists

## Learning objectives
By the end of this unit you will be able to:

1. Define and call a function with `def`, `return` and a docstring, and state what it returns without `return`. *(Remember, Understand)*
2. Explain reuse and decomposition, and break a problem into small functions. *(Understand, Apply)*
3. Use positional, keyword and default arguments, `*args` and `**kwargs`. *(Apply)*
4. Predict the value of a variable using local and global scope, the `global` keyword and the LEGB rule. *(Analyse)*
5. Write recursive functions with a correct base case, and trace their call stack. *(Apply, Analyse)*
6. Write `lambda` functions and use them with `sorted()`, `map()` and `filter()`. *(Apply)*
7. Create, index, slice and change lists, and distinguish aliasing from copying. *(Apply, Analyse)*
8. Use built-in functions and list methods to solve problems, and judge when to use `sort()` or `sorted()`. *(Apply, Evaluate)*

## Before you start
This unit uses ideas from earlier units:

- `if`, `elif` and `else`; `while` and `for` loops with `range()`; `break`, `continue`, `pass` and the first look at `return` (Unit 4, Control Statements).
- Arithmetic operators, especially `%` (remainder) and `//` (floor division), relational operators such as `>=`, and the Boolean operators `and`, `or`, `not` (Unit 3, Operators).
- Variables, the types `int`, `float`, `str` and `bool`, and `print()` (Unit 2).
- Docstrings and `help()` (Unit 1, topic 1.5).

::: check
1. What does this code print? `for i in range(2, 11, 4): print(i)`
2. What are the values of `5728 % 10` and `5728 // 10`? (Unit 3)
3. Explain the difference between `break` and `continue` inside a loop. (Unit 4)
:::

## The big picture
Ramesh runs a momo shop in Patan. With Unit 4 you can already add up one day's sales with a loop. Now he wants more: the bill for every table, the total for every day, the best day, and the sales sorted from highest to lowest. If you copy the same ten lines for every table and day, the program grows long, and one mistake must be fixed in many places.

This unit gives you two tools. A **function** lets you write code once, name it, and use it again and again. A **list** keeps many values, such as 30 days of sales, under one name. Together they make programs short, clear and easy to change.

```mermaid
%% caption: Figure 5.1 — Concept map of Unit 5
mindmap
  root((Unit 5))
    Functions
      def and return
      Reuse and decomposition
      Parameters and arguments
      Local and global scope
      Recursion
      lambda
    Lists
      Creating lists
      Indexing
      Slicing
      Built-in functions
      List methods
```

## 5.1 Syntax and basics of a function
You have already used functions such as `print()`, `len()` and `round()`. Each does a job when you *call* it by name. Can you make your own function for your own job? Yes, in two lines.

::: definition
A **function** is a named block of code that does one task. It runs only when it is **called** (used by its name).

A **function definition** is the code that creates a function. It starts with the keyword `def`.

A **built-in function** is a function that comes with Python, such as `print()` or `len()`. A **user-defined function** is a function you write yourself.
:::

In plain words: a function is like a recipe card. You write it once, and follow it each time you make momo.

### The parts of a function
Here is the general form (the syntax) of a function definition:

```text
def function_name(parameter1, parameter2):
    """Docstring: what the function does."""
    statement
    statement
    return value
```

- `function_name` follows the rules for variable names. Use a lowercase verb, such as `calculate_bill`.
- The brackets hold the **parameters** (defined below). With no parameters, the brackets are still needed.
- The colon `:` ends the **header** (the first line).
- The **body** is the indented block under the header, as in an `if` or `for` (Unit 4).
- `return value` sends a value back and ends the function.

::: definition
A **parameter** is a variable name written in the brackets of a function definition. It receives a value when the function is called.

**Return** means to send a value back to the caller. The `return` statement ends the function and gives back the value after it.

The **caller** is the line of code that calls the function.
:::

### Defining and calling
```python
# A function with no parameters and no return
def greet():
    print("Namaste! Welcome to the college lab.")

# A function with two parameters that returns a value
def momo_bill(plates, price):
    total = plates * price
    return total

greet()                      # call 1
greet()                      # call 2: the same code runs again
amount = momo_bill(3, 180)   # 3 plates at Rs 180
print("Bill:", amount)
print("Bill for 5 plates:", momo_bill(5, 180))
```

```text
Namaste! Welcome to the college lab.
Namaste! Welcome to the college lab.
Bill: 540
Bill for 5 plates: 900
```

Defining a function does **not** run it; Python only stores the code under the name. The body runs at each call.

```mermaid
%% caption: Figure 5.2 — What happens during a function call
flowchart TD
  A["Caller: momo_bill(3, 180)"] --> B["plates = 3, price = 180"]
  B --> C["Body runs: total = 540"]
  C --> D["return total"]
  D --> E["Caller gets 540"]
  E --> F["amount = 540"]
```

As Figure 5.2 shows, during a call: (1) Python jumps to the function; (2) `3` and `180` are given to `plates` and `price`; (3) the body runs; (4) `return` sends `540` back, and `momo_bill(3, 180)` is replaced by `540` at the caller.

A function must be defined *before* the line that calls it runs; otherwise Python raises `NameError` (the name is not known yet).

### return versus print
`print()` shows a value on the screen. `return` gives the value back to the program, which can store it or calculate with it.

```python
def bill_print(plates, price):
    print(plates * price)        # shows the value, gives nothing back

def bill_return(plates, price):
    return plates * price        # gives the value back

x = bill_return(2, 180) + 50     # works: 360 + 50
print("With tea:", x)
y = bill_print(2, 180)           # prints 360, but y gets None
print("y is", y)
```

```text
With tea: 410
360
y is None
```

### None: the default return value
::: definition
**None** is a special Python value that means "no value". Its type is `NoneType`.
:::

A function with no `return`, or with a bare `return` (no value after it), returns `None`. That is why `y` above is `None`, and why `bill_print(2, 180) + 50` would stop with a `TypeError`: you cannot add `None` and a number.

A function can have more than one `return`; the first one that runs ends the function (see the example below).

### Docstrings
In Unit 1 you read the docstring of `len` with `help(len)`. Now write your own. A **docstring** is a triple-quoted string written as the **first line of the body**; `help()` shows it.

```python
>>> def momo_bill(plates, price):
...     """Return the total cost of momo plates."""
...     return plates * price
...
>>> print(momo_bill.__doc__)
Return the total cost of momo plates.
>>> help(momo_bill)
Help on function momo_bill in module __main__:

momo_bill(plates, price)
    Return the total cost of momo plates.

```

`momo_bill.__doc__` is the stored docstring. Python ignores a comment (`#`) but keeps a docstring.

::: {.example title="A function for an electricity bill"}
A hostel pays for electricity by the unit. The rule (an example rule, not an official tariff) is: the first 20 units cost Rs 4 each, and every unit above 20 costs Rs 7. Write a function `electricity_bill(units)` that returns the bill.

1. **Name and parameters.** The only input is the number of units: `def electricity_bill(units):`.
2. **Docstring.** One line saying what is returned.
3. **Body with `if`/`else` (Unit 4).** If `units <= 20`, the bill is `units * 4`; otherwise `20 * 4` plus `(units - 20) * 7`.
4. **Return, do not print**, so the caller can add a service charge.
5. **Test values on both sides of 20.**

```python
def electricity_bill(units):
    """Return the electricity bill in rupees for the given units."""
    if units <= 20:
        return units * 4
    else:
        return 20 * 4 + (units - 20) * 7

print(electricity_bill(15))     # 15 * 4
print(electricity_bill(20))     # 20 * 4
print(electricity_bill(50))     # 80 + 30 * 7
```

```text
60
80
290
```

6. **Check by hand.** 50 units: 20 × 4 = 80, then 30 × 7 = 210, total 290. It matches.
:::

::: try
Write a function `area_of_room(length, breadth)` that returns the area of a rectangular room in square feet. Step 1: the header is `def area_of_room(length, breadth):`. Step 2: add a docstring. Now write the body and state what `print(area_of_room(12, 10))` shows.
:::

::: misconception
"My function printed the answer, so it returned it." It is tempting because you see the answer on the screen. But the caller receives `None`; it must `return` the value.
:::

::: keyidea
A function is defined once with `def`, runs each time it is called, and gives a value back with `return`; with no `return`, it gives back `None`.
:::

::: check
1. Explain the difference between defining a function and calling it.
2. What does this print, and why? `def f(): x = 5` then `print(f())`
3. A function must give its result to the caller so that the caller can add VAT. Should it use `print()` or `return`? Explain.
:::

## 5.2 Use of a function
Imagine a marksheet program for 60 students. Each needs a total, a percentage and a division. Without functions, you copy the same lines again and again, and if the rule for "First division" changes, you must fix every copy. Functions solve this.

::: definition
**Reuse** means writing code once and using it many times, by calling it.

**Decomposition** means breaking a big problem into smaller parts, each solved by its own function.
:::

In plain words: write each job once, give it a good name, and build the big program from these small named jobs.

### Why functions are useful
| Benefit | What it means | Momo shop example |
|---|---|---|
| Reuse | Write once, call many times. | One `table_bill()` for all 12 tables. |
| Decomposition | A big task becomes small tasks. | Bill, daily total, best day: one function each. |
| Readability | A good name explains the code. | `daily_total(sales)` reads like English. |
| Easy to change | A change is made in one place. | VAT changes: edit one line. |
| Easy to test | Each function can be tested alone. | Check `table_bill(2, 180)` gives 360. |

### Decomposition in practice
```mermaid
%% caption: Figure 5.3 — Decomposing a marksheet program into functions
flowchart TD
  A[Marksheet program] --> R["report(name, m1, m2, m3)"]
  R --> P["percentage(m1, m2, m3)"]
  R --> D["division(percent)"]
```

In Figure 5.3, the big job becomes three small functions; the main program calls `report()` for each student, and `report()` calls the other two. The example below builds exactly this.

### Returning several values
Sometimes one function has two results, for example the total *and* the average. You can write several values after `return`, separated by commas. Python packs them into one **tuple**.

::: definition
A **tuple** is an ordered group of values written in round brackets, such as `(240, 80.0)`. You cannot change a tuple after it is made. Unit 6 covers tuples fully.

**Unpacking** means giving each value of a group to its own variable in one line: `a, b = (1, 2)` makes `a` equal to 1 and `b` equal to 2.
:::

```python
def total_and_average(m1, m2, m3):
    """Return the total and the average of three marks."""
    total = m1 + m2 + m3
    average = total / 3
    return total, average          # two values, packed into a tuple

result = total_and_average(70, 85, 85)
print(result)
t, avg = total_and_average(70, 85, 85)   # unpack into two variables
print("Total:", t, "Average:", avg)
```

```text
(240, 80.0)
Total: 240 Average: 80.0
```

### Functions calling functions
A function can call another function, so small functions join to make bigger ones.

::: {.example title="A marksheet built from small functions"}
The college uses this rule (an example for practice): 80% or more is "Distinction", 60% or more is "First division", 45% or more is "Second division", 40% or more is "Pass", and below 40% is "Fail". Each subject is out of 100. Write a program for a student with three marks.

1. **Decompose.** The jobs are: find the percentage, and find the division. Each becomes a function.
2. **Write `percentage()`.** It adds the marks and divides by the full marks (300), times 100. It *returns* the value, rounded to 2 decimal places with `round()`.
3. **Write `division()`.** It uses an `if`-`elif` chain (Unit 4). The order matters: test the highest limit first.
4. **Write `report()`.** It calls the other two, so it reuses them.
5. **Call `report()` for each student.** Three students need three short lines, not three copies of the code.

```python
def percentage(m1, m2, m3):
    """Return the percentage for three marks out of 100 each."""
    return round((m1 + m2 + m3) / 300 * 100, 2)

def division(percent):
    """Return the division for a percentage."""
    if percent >= 80:
        return "Distinction"
    elif percent >= 60:
        return "First division"
    elif percent >= 45:
        return "Second division"
    elif percent >= 40:
        return "Pass"
    else:
        return "Fail"

def report(name, m1, m2, m3):
    """Print one student's result, using the two functions above."""
    p = percentage(m1, m2, m3)
    print(name, p, division(p))

report("Sita", 85, 78, 90)
report("Hari", 55, 62, 48)
report("Gita", 30, 41, 35)
```

```text
Sita 84.33 Distinction
Hari 55.0 Second division
Gita 35.33 Fail
```

6. **Check one by hand.** Hari: 55 + 62 + 48 = 165; 165 / 300 × 100 = 55.0, which is at least 45 but below 60, so "Second division".
:::

::: try
Add a function `grace(marks)` that returns `marks + 5` if `marks` is between 35 and 39 (inclusive), and `marks` unchanged otherwise. Step 1: the header is `def grace(marks):`. Step 2: the condition is `35 <= marks <= 39`. Finish the function, then state what `grace(37)` and `grace(50)` return.
:::

::: misconception
"Functions are only useful when code is repeated." It is tempting because reuse is the first benefit you meet. But even code used once is clearer as a well-named function: `division(p)` tells the reader *what* happens without showing *how*. Decomposition alone is a good reason to write functions.
:::

::: keyidea
Functions let you write each job once (reuse) and split a big problem into small, named, testable parts (decomposition).
:::

::: check
1. Give two reasons why a program for 60 students should use functions, not copied code.
2. What does `return 5, 10` give back to the caller, and how can the caller put the two values in two variables?
3. The college changes "First division" from 60% to 65%. In the marksheet example, how many lines must you change, and why?
:::

## 5.3 Parameters and Arguments in a function
A bus fare function needs the distance, and sometimes whether the passenger is a student. Must the caller always give both values? In what order? Python offers several ways to pass values.

::: definition
An **argument** is the actual value given to a function when it is called. In `momo_bill(3, 180)`, the arguments are `3` and `180`.

A **parameter** (defined in 5.1) is the name in the definition that receives the argument. In `def momo_bill(plates, price):`, the parameters are `plates` and `price`.
:::

In plain words: parameters are the empty boxes in the definition; arguments are the things you put in the boxes when you call.

### Positional arguments
Arguments given in order are **positional arguments**. The first argument goes to the first parameter, the second to the second, and so on.

With `def intro(name, city): print(name, "lives in", city)`, the call `intro("Sita", "Pokhara")` prints `Sita lives in Pokhara`, but `intro("Pokhara", "Sita")` prints `Pokhara lives in Sita`. Python gives no error for the wrong order; the meaning is simply wrong. The number of arguments must match, however:

```python
>>> def intro(name, city):
...     print(name, "lives in", city)
...
>>> intro("Sita")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: intro() missing 1 required positional argument: 'city'
```

### Keyword arguments
A **keyword argument** is given as `parameter_name=value`. Now the order does not matter, because each value is matched by name.

```python
def intro(name, city):
    print(name, "lives in", city)

intro(city="Butwal", name="Ram")       # keyword arguments
intro("Gita", city="Dharan")           # positional first, then keyword
```

```text
Ram lives in Butwal
Gita lives in Dharan
```

Rule: positional arguments must come **before** keyword arguments in a call.

```python
>>> intro(name="Gita", "Dharan")
  File "<stdin>", line 1
    intro(name="Gita", "Dharan")
                               ^
SyntaxError: positional argument follows keyword argument
```

### Default arguments
A **default parameter** has a value in the definition, written `parameter=value`. If the caller does not give an argument for it, the default is used.

```python
def bus_fare(km, student=False):
    """Return the bus fare: Rs 20 plus Rs 2 per km; students pay 45% less."""
    fare = 20 + 2 * km
    if student:
        fare = fare * 0.55
    return round(fare)

print(bus_fare(10))                 # student uses the default, False
print(bus_fare(10, True))           # positional
print(bus_fare(10, student=True))   # keyword
```

```text
40
22
22
```

(The fare rule is an example for practice, not a real fare chart.) Rule: in the definition, parameters with defaults must come **after** parameters without defaults. `def bus_fare(student=False, km):` is a SyntaxError. Never use a list as a default value; see "the mutable default trap" in 5.11.

```mermaid
%% caption: Figure 5.4 — How arguments are matched to parameters
flowchart LR
  A["bus_fare(10, student=True)"] --> B["10 by position"]
  A --> C["True by name"]
  B --> D["km = 10"]
  C --> E["student = True"]
```

Figure 5.4: Python fills parameters by position from the left, then by name; any parameter still empty takes its default.

### Any number of arguments: *args
What if a function must add any number of prices? Put `*` before a parameter name. It collects **all extra positional arguments** into a tuple. By custom it is called `args`.

```python
def total(*prices):
    print(prices)             # a tuple
    s = 0
    for p in prices:          # a for loop works on a tuple
        s = s + p
    return s

print(total(180, 60))
print(total(120, 150, 90, 40))
print(total())
```

```text
(180, 60)
240
(120, 150, 90, 40)
400
()
0
```

### Any number of keyword arguments: **kwargs
Two stars, `**`, collect all extra **keyword** arguments into a **dictionary**: a collection of *key: value* pairs in curly brackets (Unit 6). Here you only loop over it. By custom it is called `kwargs`. `details[key]` gives the value stored under a key; for example `details["year"]` is `1`.

```python
def student_card(name, **details):
    print("Name:", name)
    for key in details:                 # each key, such as 'college'
        print(" ", key, "=", details[key])   # details[key]: the value for that key

student_card("Sita", college="Patan Campus", year=1)
```

```text
Name: Sita
  college = Patan Campus
  year = 1
```

### Order of parameters
When you mix kinds, write them in this order in the definition:

```text
def f(positional, default=value, *args, **kwargs):
```

| Kind | In the definition | In the call | Order matters? | Can be left out? |
|---|---|---|---|---|
| Positional | `def f(a, b)` | `f(1, 2)` | yes | no |
| Keyword | `def f(a, b)` | `f(b=2, a=1)` | no | no |
| Default | `def f(a, b=5)` | `f(1)` or `f(1, 7)` | yes, by position | yes |
| `*args` | `def f(*args)` | `f(1, 2, 3)` | kept in a tuple | yes |
| `**kwargs` | `def f(**kwargs)` | `f(x=1, y=2)` | kept in a dictionary | yes |

::: {.example title="A tea shop order with default and keyword arguments"}
Milk tea costs Rs 30 a cup, and most customers want 1 cup with sugar. Write a function returning the price and a description, so that the common order needs no arguments.

1. **Parameters with defaults:** `cups=1`, `sugar=True`, `price=30`.
2. **Return two values** (cost and description), as in 5.2.
3. **Call it in different ways.**

```python
def tea_order(cups=1, sugar=True, price=30):
    """Return the cost and a description of a tea order."""
    if sugar:
        kind = "with sugar"
    else:
        kind = "without sugar"
    return cups * price, kind

print(tea_order())                       # all defaults
print(tea_order(3))                      # cups by position
print(tea_order(2, sugar=False))         # mix
print(tea_order(price=40, cups=2))       # keywords, any order
```

```text
(30, 'with sugar')
(90, 'with sugar')
(60, 'without sugar')
(80, 'with sugar')
```

4. **Read the last call.** `cups=2` and `price=40` are matched by name; `sugar` was not given, so it keeps its default `True`. Cost: 2 × 40 = 80.
:::

::: try
Write `simple_interest(principal, rate=10, years=1)` that returns `principal * rate * years / 100`. Step 1: `simple_interest(5000)` uses rate 10 and 1 year, so it returns 500.0. What do `simple_interest(5000, years=3)` and `simple_interest(5000, 8, 2)` return?
:::

::: misconception
"A keyword argument can come anywhere in the call." It is tempting because keyword arguments ignore order among themselves. But a positional argument after a keyword argument, such as `intro(name="Gita", "Dharan")`, is a SyntaxError. Positional arguments always come first.
:::

::: keyidea
Parameters are names in the definition; arguments are values in the call, matched by position, by keyword, or taken from a default, while `*args` and `**kwargs` collect any extra ones.
:::

::: check
1. In `def area(l, b=1):` and the call `area(5)`, name the parameters and the arguments. What is `b`?
2. Why is `def f(a=1, b):` an error, but `def f(a, b=1):` correct?
3. You want a function `average(...)` that works for 2 marks or for 10 marks. Which kind of parameter would you use, and why?
:::

## 5.4 The local and global scope of a variable
A variable `total` is created inside a function. Can the main program use it? If the main program also has a `total`, which one does Python use? It depends on *where* each variable was created.

::: definition
The **scope** of a variable is the part of the program where that variable can be used.

A **local variable** is created inside a function (including its parameters). It exists only while the function runs and can be used only inside that function.

A **global variable** is created in the main program, outside every function. It can be read anywhere in the file, including inside functions.
:::

In plain words: a local variable is like a note on one classroom's whiteboard, wiped when the class ends; a global variable is like the notice on the college main board, which every room can read.

### Local variables disappear
```python
>>> def make_tea():
...     cups = 4              # local variable
...     print("Inside:", cups)
...
>>> make_tea()
Inside: 4
>>> print(cups)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'cups' is not defined
```

`cups` was created when `make_tea()` ran and was removed when it finished. Each call creates fresh local variables.

### Reading a global variable
```python
VAT = 0.13                       # global variable

def price_with_vat(price):
    return round(price * (1 + VAT), 2)    # reads the global VAT

print(price_with_vat(200))
```

```text
226.0
```

### Same name, different variables
If you **assign** to a name inside a function, Python makes a new *local* variable, even if a global one has the same name. The global is not touched (see the worked example below).

### The global keyword
To assign a new value to a global variable inside a function, declare it with the keyword `global` first.

```python
visitors = 0               # global counter

def new_visitor():
    global visitors        # use the global visitors, not a new local one
    visitors = visitors + 1

new_visitor()
new_visitor()
new_visitor()
print("Visitors today:", visitors)
```

```text
Visitors today: 3
```

Without `global`, the line `visitors = visitors + 1` fails. Because of the assignment, Python treats `visitors` as local in the whole function, so it tries to read a local `visitors` that has no value yet:

```python
>>> visitors = 0
>>> def new_visitor():
...     visitors = visitors + 1
...
>>> new_visitor()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 2, in new_visitor
UnboundLocalError: cannot access local variable 'visitors' where it is not associated with a value
```

(This wording is from Python 3.11 and later; older versions say "local variable 'visitors' referenced before assignment".)

Use `global` rarely: such functions are hard to test and reuse. Better: take values in through parameters and send results out with `return`. Note that `global` is needed only to *assign* a new value to the name. Changing a global list in place, such as `orders.append("momo")`, works without it, because the name `orders` itself is not assigned.

### The LEGB rule (simplified)
When Python meets a name, where does it look? It searches four scopes, in this order, and uses the **first** match:

- **L, Local**: names created in the current function.
- **E, Enclosing**: names in an outer function, when one function is inside another.
- **G, Global**: names created in the main program.
- **B, Built-in**: names that come with Python, such as `print` and `len`.

If the name is in none of them, Python raises a `NameError`.

```mermaid
%% caption: Figure 5.5 — The LEGB search order
flowchart LR
  A[Name used] --> L[Local]
  L -->|not found| E[Enclosing]
  E -->|not found| G[Global]
  G -->|not found| B[Built-in]
  B -->|not found| X[NameError]
```

```python
x = "global x"

def outer():
    x = "enclosing x"
    def inner():
        print(x)          # not in L (inner), so found in E (outer)
    inner()

outer()
print(x)                  # found in G
print(len("momo"))        # len is found in B, the built-in scope
```

```text
enclosing x
global x
4
```

::: {.example title="Tracing scope step by step"}
Predict the output, then check it.

```python
rate = 5

def interest(amount):
    rate = 8
    return amount * rate / 100

print(interest(1000))
print(rate)
```

```text
80.0
5
```

1. **Line 1** creates a global `rate` = 5.
2. **Calling `interest(1000)`** creates a local `amount` = 1000.
3. **`rate = 8`** is an assignment inside the function, so it creates a *local* `rate` = 8. The global is not changed.
4. **`amount * rate / 100`**: by LEGB, Python finds `rate` in the Local scope first, so it uses 8: 1000 × 8 / 100 = 80.0. (`/` always gives a `float`, Unit 3.)
5. **After the call**, the local variables are gone. `print(rate)` finds the global `rate`, which is still 5.
:::

::: {.interactive file="function-scope.html"}
Step through the `rate` program and watch the two boxes of names. Then predict: what are the two output lines if you add `global rate` as the first line inside `interest()`? Add the line on the page and run it again.
:::

::: try
Predict the output. Step 1: `total` starts as global 100. Step 2: `add_bonus()` uses `global total`. What does the last line print?

```python
total = 100

def add_bonus():
    global total
    total = total + 20

add_bonus()
add_bonus()
print(total)
```
:::

::: misconception
"If I change a variable with the same name inside a function, the outside variable changes too." It is tempting because the names are the same. But an assignment inside a function creates a new local variable. The global gets a new value only if you declare it with `global`.
:::

| Point | Local variable | Global variable |
|---|---|---|
| Where created | inside a function (or as a parameter) | in the main program, outside all functions |
| Where it can be used | only inside that function | anywhere in the file |
| How long it lives | only while the function runs | until the program ends |
| Changing it inside a function | normal assignment | assigning a new value needs `global name` first; changing a list's elements (e.g. `.append()`) does not |

::: keyidea
A variable assigned inside a function is local to that function; Python looks up names in the order Local, Enclosing, Global, Built-in, and can assign a new value to a global name only after `global`.
:::

::: check
1. Explain why `print(cups)` after `make_tea()` gives a `NameError`.
2. What goes wrong if you write `visitors = visitors + 1` inside a function without `global visitors`?
3. If you create a global variable named `len` and then call `len("abc")`, what happens? Use LEGB to explain.
:::

## 5.5 Recursive functions
Between two mirrors you see a mirror inside a mirror inside a mirror. Some problems also contain a smaller copy of themselves. The factorial of 5 is 5 times the factorial of 4, which is 4 times the factorial of 3. A function that calls itself solves such problems in a few lines.

::: definition
**Recursion** is a way of solving a problem by solving a smaller copy of the same problem.

A **recursive function** is a function that calls itself.

The **base case** is the simplest input, which the function answers directly, without calling itself. It stops the recursion.

The **recursive case** is the part where the function calls itself with a smaller input, moving towards the base case.
:::

In plain words: "I can do this job if someone does a slightly smaller one for me"; the smallest job is done directly.

### Factorial
The **factorial** of a whole number $n$, written $n!$, is the product $n \times (n-1) \times \dots \times 2 \times 1$, where $n$ is a non-negative integer. By definition $0! = 1$. So $4! = 4 \times 3 \times 2 \times 1 = 24$. Notice that $n! = n \times (n-1)!$. That sentence is already a recursive rule.

```python
def factorial(n):
    """Return n! for a whole number n >= 0."""
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case: smaller input

print(factorial(4))
print(factorial(0))
```

```text
24
1
```

### The call stack
::: definition
The **call stack** is the list Python keeps of the function calls that have started but not yet finished. A new call is placed on top; when a call returns, it is removed from the top.
:::

Each call waits for the smaller call to return. The calls pile up, then finish in reverse order:

```mermaid
%% caption: Figure 5.6 — Call stack for factorial(4)
sequenceDiagram
  participant M as main
  participant F4 as factorial(4)
  participant F3 as factorial(3)
  participant F2 as factorial(2)
  participant F1 as factorial(1)
  participant F0 as factorial(0)
  M->>F4: call
  F4->>F3: 4 * factorial(3)
  F3->>F2: 3 * factorial(2)
  F2->>F1: 2 * factorial(1)
  F1->>F0: 1 * factorial(0)
  F0-->>F1: returns 1
  F1-->>F2: returns 1
  F2-->>F3: returns 2
  F3-->>F4: returns 6
  F4-->>M: returns 24
```

In Figure 5.6, solid arrows are calls going *down*; the stack grows to five waiting calls. `factorial(0)`, the base case, returns 1 at once. Dashed arrows carry results *back up*: 1 × 1 = 1, 2 × 1 = 2, 3 × 2 = 6, 4 × 6 = 24.

### Fibonacci numbers
The **Fibonacci sequence** starts 0, 1, and each next number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, … In symbols, $F(0) = 0$, $F(1) = 1$ and $F(n) = F(n-1) + F(n-2)$ for $n \ge 2$, where $F(n)$ is the number at position $n$, counting from 0. This needs **two** base cases.

```python
def fib(n):
    """Return the n-th Fibonacci number, counting from fib(0) = 0."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

for i in range(10):
    print(fib(i), end=" ")
print()
```

```text
0 1 1 2 3 5 8 13 21 34 
```

(`end=" "` makes `print()` end with a space instead of a new line; the last `print()` ends the line.)

```mermaid
%% caption: Figure 5.7 — Calls made by fib(4)
flowchart TD
  A["fib(4)"] --> B["fib(3)"]
  A --> C["fib(2)"]
  B --> D["fib(2)"]
  B --> E["fib(1)"]
  D --> F["fib(1)"]
  D --> G["fib(0)"]
  C --> H["fib(1)"]
  C --> I["fib(0)"]
```

Figure 5.7 shows a weakness: `fib(2)` is calculated twice and `fib(1)` three times. `fib(35)` makes almost 30 million calls and takes seconds on a typical computer (the time depends on the machine); a loop that remembers the last two numbers is much faster.

### Sum of digits
To add the digits of 5728, take the last digit with `% 10` and the rest of the number with `// 10` (Unit 3): `5728 % 10` is 8 and `5728 // 10` is 572. So "sum of digits of 5728" = 8 + "sum of digits of 572".

```python
def sum_digits(n):
    """Return the sum of the digits of a whole number n >= 0."""
    if n < 10:                          # base case: one digit
        return n
    return n % 10 + sum_digits(n // 10)

print(sum_digits(5728))     # 5 + 7 + 2 + 8
```

```text
22
```

### When recursion never stops: RecursionError
If there is no base case, or the input never reaches it, the function calls itself again and again. Each call takes memory on the call stack, so Python sets a **recursion limit**: the largest number of nested calls allowed, 1000 by default. Beyond it, Python raises `RecursionError`.

```python
>>> import sys
>>> sys.getrecursionlimit()
1000
>>> def forever(n):
...     return forever(n + 1)      # no base case
...
>>> forever(1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 2, in forever
  File "<stdin>", line 2, in forever
  File "<stdin>", line 2, in forever
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```

`sys` is a standard module (Unit 1) with information about the Python system. `sys.setrecursionlimit()` can raise the limit, but without a correct base case that only delays the error. Because of the limit, a recursive `factorial(5000)` fails, while a loop handles it easily.

::: {.example title="Recursive power function"}
Write a recursive function `power(base, exp)` that returns $base^{exp}$ for a whole number `exp` ≥ 0, without using `**`.

1. **Smaller copy.** $2^5 = 2 \times 2^4$; in general $base^{exp} = base \times base^{exp-1}$.
2. **Base case.** Any number to the power 0 is 1: `if exp == 0: return 1`.
3. **Progress.** `exp - 1` is smaller each time, so `exp` reaches 0.
4. **Write and test.**

```python
def power(base, exp):
    """Return base to the power exp, for exp >= 0."""
    if exp == 0:                          # base case
        return 1
    return base * power(base, exp - 1)    # recursive case

print(power(2, 5))
print(power(3, 4))
```

```text
32
81
```

5. **Trace `power(2, 3)`.** It calls `power(2, 2)`, then `power(2, 1)`, then `power(2, 0)`, which returns 1. Going back: 2 × 1 = 2, 2 × 2 = 4, 2 × 4 = 8.
:::

::: try
Write a recursive function `count_down(n)` that prints `n`, `n - 1`, …, `1` and then `Go!`. Step 1: the base case is `n == 0`; then print `Go!` and stop. Step 2: otherwise print `n` and call `count_down(n - 1)`. Write the function and state the output of `count_down(3)`.
:::

| Point | Recursion | Loop (iteration) |
|---|---|---|
| How it repeats | the function calls itself | `while` or `for` repeats a block |
| How it stops | a base case | the loop condition becomes false |
| Code length | often shorter for self-similar problems | sometimes longer |
| Memory | one stack entry per call; limit 1000 | little extra |
| If it never stops | `RecursionError` | an infinite loop |
| Good for | problems with smaller copies of themselves, such as factorial or nested lists (recursive Fibonacci is clear but slow) | counting, large repeated jobs |

::: misconception
"A base case is optional; the function will stop by itself." It is tempting because the recursive line looks complete. Without a base case nothing tells the function to stop, so it calls itself until Python raises `RecursionError`. Every recursive function needs a base case, and every recursive call must move closer to it.
:::

::: keyidea
A recursive function solves a problem by calling itself on a smaller input, and its base case stops the calls; without one, Python raises `RecursionError` after about 1000 calls.
:::

::: check
1. In `sum_digits`, what is the base case, and how does each call move towards it?
2. What goes wrong with `def f(n): return n * f(n - 1)`? Name the error.
3. Draw (or write) the chain of calls and returned values for `factorial(3)`.
:::

## 5.6 The lambda function
Sometimes you need a tiny function only once, for example "the marks of a student", so that Python can sort students by marks. A full `def` feels heavy for this. Python lets you write it in one line, without a name.

::: definition
A **lambda function** is a small, nameless (anonymous) function written in one line with the keyword `lambda`. Its body is one **expression**, whose value is returned automatically.

Syntax: `lambda parameters: expression`
:::

In plain words: `lambda x: x * x` means "a function that takes `x` and gives back `x * x`".

```python
square = lambda x: x * x            # same as: def square(x): return x * x
add = lambda a, b: a + b
result = lambda marks: "Pass" if marks >= 40 else "Fail"
print(square(6), add(150, 30), result(55), result(32))
```

```text
36 180 Pass Fail
```

A lambda cannot contain statements such as `if` blocks, loops or `return`. It may use a **conditional expression**, `value1 if condition else value2`, a one-line `if`, as in `result` above. The real use of lambda is to pass a small function *into* another function. To see this, you need a list.

::: definition
A **list** is an ordered collection of values written in square brackets, such as `[250, 120, 80]`. Topic 5.7 covers lists fully; here you only need to read one.
:::

### lambda with sorted()
`sorted(collection)` returns a new list in increasing order. Its **key** parameter takes a function. Python calls that function on each item and sorts by the results.

```python
names = ["Sita", "Hari", "Bishnu", "Om"]
print(sorted(names))                              # alphabetical
print(sorted(names, key=len))                     # by length, built-in len

students = [["Sita", 78], ["Hari", 91], ["Gita", 65]]
print(sorted(students, key=lambda s: s[1]))       # by marks
```

```text
['Bishnu', 'Hari', 'Om', 'Sita']
['Om', 'Sita', 'Hari', 'Bishnu']
[['Gita', 65], ['Sita', 78], ['Hari', 91]]
```

Each student here is a small list `[name, marks]`, so `s[1]` is the marks (indexing from 0 is explained in 5.8). When two items have the same key, `sorted()` keeps their original order: with `key=len`, "Sita" and "Hari" both have length 4, so "Sita" stays before "Hari". Notice `key=len`, not `key=len()`: without brackets, `len` means the function itself, which `sorted()` calls for each item; `len()` with brackets would call it at once.

### lambda with map()
`map(function, collection)` applies the function to **every** item. It gives back a *map object*, which produces the results one by one; wrap it in `list()` to see them all.

```python
prices = [100, 180, 250]
with_vat = list(map(lambda p: round(p * 1.13, 2), prices))   # 13% VAT
print(with_vat)
```

```text
[113.0, 203.4, 282.5]
```

### lambda with filter()
`filter(function, collection)` keeps only the items for which the function returns `True` (or any value Python counts as true, see 5.10).

```python
marks = [45, 32, 78, 39, 90, 40]
passed = list(filter(lambda m: m >= 40, marks))
print(passed)
```

```text
[45, 78, 90, 40]
```

```mermaid
%% caption: Figure 5.8 — map() changes every item; filter() keeps some
flowchart LR
  A["[45, 32, 78]"] -->|"map: m + 5"| B["[50, 37, 83]"]
  A -->|"filter: m >= 40"| C["[45, 78]"]
```

::: {.example title="Sorting a momo shop's daily sales"}
A momo shop recorded `[day, sales in Rs]` for five days. Find (a) the days sorted from highest to lowest sales and (b) the days with sales above Rs 5000.

1. **Sort by the second item, highest first.** Use `key=lambda d: d[1]` and `reverse=True` (a parameter of `sorted()` that reverses the order).
2. **Keep only some items** with `filter()`. The test is `d[1] > 5000`.

```python
sales = [["Sun", 4200], ["Mon", 3900], ["Tue", 5100],
         ["Wed", 4800], ["Thu", 6100]]

best_first = sorted(sales, key=lambda d: d[1], reverse=True)
print(best_first)

big_days = list(filter(lambda d: d[1] > 5000, sales))
print(big_days)
```

```text
[['Thu', 6100], ['Tue', 5100], ['Wed', 4800], ['Sun', 4200], ['Mon', 3900]]
[['Tue', 5100], ['Thu', 6100]]
```

3. **Note** that `sorted()` did not change `sales`: `filter()` still shows the days in their original order.
:::

::: try
`words = ["dal", "bhat", "tarkari", "achar"]`. Step 1: `list(map(lambda w: len(w), words))` gives the length of each word. Write it, and then use `filter()` with a lambda to keep only words longer than 4 letters. What are the two results?
:::

| Point | `def` function | `lambda` function |
|---|---|---|
| Name | always has a name | anonymous (no name) |
| Body | any number of statements | one expression only |
| `return` | written explicitly | automatic |
| Best for | any real, reusable task | a tiny function passed to `sorted()`, `map()`, `filter()` |

::: misconception
"A lambda is faster or more powerful than a `def` function." It is tempting because it is shorter. But a lambda is just a normal function without a name, and it is *more limited*: only one expression. Use it only for tiny, one-time functions.
:::

::: keyidea
`lambda parameters: expression` makes a small nameless function, most useful as the `key` of `sorted()` or the function given to `map()` and `filter()`.
:::

::: check
1. Rewrite `def double(x): return 2 * x` as a lambda.
2. Explain the difference between what `map()` and `filter()` do, with one example each.
3. Why can you not write a `for` loop inside a lambda?
:::

## 5.7 Creating Lists
Ramesh records momo sales for 30 days. Should he make 30 variables, `day1` to `day30`? Then no loop can go through them. A list keeps all 30 values under one name, in order.

::: definition
A **list** is an ordered, changeable collection of values, written inside square brackets `[ ]` and separated by commas.

An **element** (or **item**) is one value inside a list.

**Mutable** means "can be changed after it is created". Lists are mutable. Strings and tuples are **immutable** (cannot be changed).
:::

In plain words: a list is a numbered row of boxes on one labelled shelf. You can put things in, take them out or swap them.

### Ways to create a list
```python
sales = [4200, 3900, 5100]              # numbers
subjects = ["Python", "Maths", "English"]
mixed = ["Sita", 19, 3.8, True]         # different types are allowed
empty = []                              # an empty list
nested = [["Sita", 78], ["Hari", 91]]   # a list of lists
print(sales, subjects)
print(mixed, empty)
print(nested)
print(type(sales))
```

```text
[4200, 3900, 5100] ['Python', 'Maths', 'English']
['Sita', 19, 3.8, True] []
[['Sita', 78], ['Hari', 91]]
<class 'list'>
```

### The list() function
`list()` makes a new list from any **iterable**: a value whose items can be visited one by one in a `for` loop, such as a string, a `range()` or another list.

```python
print(list("momo"))             # each character becomes an element
print(list(range(1, 6)))        # numbers 1 to 5
```

```text
['m', 'o', 'm', 'o']
[1, 2, 3, 4, 5]
```

### Joining and repeating lists
On lists, `+` (Unit 3) joins two lists into a new one and `*` repeats a list.

```python
morning = ["tea", "toast"]
evening = ["momo"]
print(morning + evening)
print([0] * 5)                  # five zeros, e.g. a starting score for 5 players
```

```text
['tea', 'toast', 'momo']
[0, 0, 0, 0, 0]
```

### Building a list with a loop
When the values are not known in advance, start with an empty list and add elements one at a time. `lst.append(x)` adds `x` to the end of `lst` (more in 5.11).

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)
```

```text
[1, 4, 9, 16, 25]
```

### List comprehension (a short way)
::: definition
A **list comprehension** is a one-line way to build a new list from an iterable: `[expression for item in iterable]`, optionally followed by `if condition`.
:::

```python
squares = [n * n for n in range(1, 6)]
evens = [n for n in range(1, 11) if n % 2 == 0]
print(squares)
print(evens)
```

```text
[1, 4, 9, 16, 25]
[2, 4, 6, 8, 10]
```

The first line does the job of the 3-line loop above: read it as "`n * n` for each `n` in `range(1, 6)`". The second keeps only even `n`. Use comprehensions for short cases and a loop for long logic.

```mermaid
%% caption: Figure 5.9 — A list is one name for an ordered row of values
flowchart LR
  S["sales"] --> L
  subgraph L[List object]
    A["4200"] --- B["3900"] --- C["5100"]
  end
```

In Figure 5.9, the name `sales` **refers to** one list object that holds the elements in order. This picture matters in 5.8.

::: {.example title="A list of daily temperatures"}
A weather station in Jumla records a week's morning temperatures, but in Fahrenheit. Make a list of Celsius values, rounded to 1 decimal place, using $C = (F - 32) \times 5 / 9$, where $F$ is the temperature in degrees Fahrenheit and $C$ the same temperature in degrees Celsius.

1. **Store the readings in a list**, in day order: `[41, 39.2, 35.6, 32, 37.4, 42.8, 44.6]`.
2. **Create an empty result list**, because we will add values one by one.
3. **Loop over the readings**, convert each, and `append()` it.

```python
fahrenheit = [41, 39.2, 35.6, 32, 37.4, 42.8, 44.6]

celsius = []
for f in fahrenheit:
    celsius.append(round((f - 32) * 5 / 9, 1))
print(celsius)
```

```text
[5.0, 4.0, 2.0, 0.0, 3.0, 6.0, 7.0]
```

4. **Check one value by hand.** 41 °F: (41 − 32) × 5 / 9 = 9 × 5 / 9 = 5.0 °C.
:::

::: try
Make a list of the multiplication table of 7 (7, 14, …, 70). Step 1: start with `table = []`. Step 2: loop `for i in range(1, 11):`. Finish it with `append()`, then write the same list as a list comprehension. What is the last element?
:::

::: misconception
"A list can hold only one type of value." It is tempting because most lists hold one kind of value (all marks, all names). But a Python list can hold any mix of types, even other lists.
:::

::: keyidea
A list is an ordered, mutable collection written in `[ ]`, created directly, with `list()`, with a loop and `append()`, or with a list comprehension.
:::

::: check
1. What does `list("Nepal")` return?
2. What is the difference between `[0] * 3` and `[0, 3]`?
3. Write a list comprehension that gives the odd numbers from 1 to 9.
:::

## 5.8 Accessing the elements of a List
You have a list of 7 temperatures. How do you get just Wednesday's, or the last day's? Each element has a position number that you use to reach it.

::: definition
An **index** is the position number of an element in a list. The first element has index 0.

**Indexing** means getting one element by writing its index in square brackets: `lst[i]`.

A **negative index** counts from the end: `lst[-1]` is the last element, `lst[-2]` the second last.
:::

In plain words: the boxes on the shelf are numbered from 0 at the left. You can also count from the right using −1, −2, ….

### Positive and negative indices
For `days = ["Sun", "Mon", "Tue", "Wed", "Thu"]`:

| Element | `"Sun"` | `"Mon"` | `"Tue"` | `"Wed"` | `"Thu"` |
|---|---|---|---|---|---|
| Positive index | 0 | 1 | 2 | 3 | 4 |
| Negative index | −5 | −4 | −3 | −2 | −1 |

```python
>>> days = ["Sun", "Mon", "Tue", "Wed", "Thu"]
>>> days[0]
'Sun'
>>> days[3]
'Wed'
>>> days[-1]
'Thu'
>>> days[-5]
'Sun'
>>> len(days)
5
```

For a list of length $n$, the valid positive indices are $0$ to $n-1$, and the valid negative indices are $-1$ to $-n$. Index `-1` is the same as `len(days) - 1`.

### IndexError
An index outside this range is an error:

```python
>>> days = ["Sun", "Mon", "Tue", "Wed", "Thu"]
>>> days[5]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: list index out of range
```

With 5 elements, the last index is 4, not 5. This "one too far" mistake is very common.

### Changing an element
Lists are mutable, so you can assign to an index:

```python
marks = [56, 72, 38, 90]
marks[2] = 41                 # re-checked paper: 38 becomes 41
marks[-1] = marks[-1] - 2     # last element: 90 becomes 88
print(marks)
marks[0], marks[1] = marks[1], marks[0]    # swap the first two
print(marks)
```

```text
[56, 72, 41, 88]
[72, 56, 41, 88]
```

The swap line uses unpacking (5.2): the right side is worked out first. Strings are immutable, so `"momo"[0] = "M"` is a `TypeError`.

### Going through a list with a loop
`for f in fruits:` visits each element (Unit 4). To get positions too, loop over the indices:

```python
fruits = ["apple", "banana", "litchi"]
for i in range(len(fruits)):        # i = 0, 1, 2
    print(i, fruits[i])
```

```text
0 apple
1 banana
2 litchi
```

### Membership with in
`x in lst` is `True` if `x` is an element of `lst`; `not in` is the opposite.

```python
>>> fruits = ["apple", "banana", "litchi"]
>>> "litchi" in fruits
True
```

### Nested lists
For a list of lists, use two indices: the first picks the inner list, the second picks the element in it.

```python
>>> students = [["Sita", 78], ["Hari", 91], ["Gita", 65]]
>>> students[1]
['Hari', 91]
>>> students[1][0]
'Hari'
>>> students[2][1]
65
```

### Aliasing: two names, one list
::: definition
**Aliasing** happens when two names refer to the **same** object. A change made through one name is seen through the other.

A **copy** is a new, separate list with the same elements. `list(a)`, `a[:]` and `a.copy()` all make a **shallow copy**: the outer list is new, but any inner lists are *shared* with the original, not copied.
:::

```python
a = [10, 20, 30]
b = a              # NOT a copy: b is another name for the same list
b[0] = 99
print("a:", a)
print("b:", b)
print(a is b)      # is: True when both names refer to the same object

c = list(a)        # a shallow copy (also a[:] in 5.9 or a.copy() in 5.11)
c[0] = 1
print("a:", a)
print("c:", c)
print(a is c)
```

```text
a: [99, 20, 30]
b: [99, 20, 30]
True
a: [99, 20, 30]
c: [1, 20, 30]
False
```

The operator `is` gives `True` only when both names refer to the very same object; `==` checks whether the values are equal.

For a list of numbers or strings, a shallow copy is all you need. For a list of lists, be careful: the copy holds the *same* inner lists.

```python
students = [["Sita", 78], ["Hari", 91]]
c2 = students.copy()         # shallow copy: a new outer list only
c2[0][1] = 99                # changes the inner list both share
print(students)
print(c2 is students, c2[0] is students[0])
```

```text
[['Sita', 99], ['Hari', 91]]
False True
```

`c2` is a new outer list (`c2 is students` is `False`), but `c2[0]` and `students[0]` are the same inner list, so the change shows in both. To copy the inner lists too, Python's standard module `copy` has `copy.deepcopy()` (a **deep copy**); you will rarely need it in this course.

```mermaid
%% caption: Figure 5.10 — Aliasing, shallow copy, and shared inner lists
flowchart LR
  A[a] --> L1["[99, 20, 30]"]
  B[b] --> L1
  C[c] --> L2["[1, 20, 30]"]
  S[students] --> O1["outer list (students)"]
  CC[c2] --> O2["outer list (copy)"]
  O1 --> I1["['Sita', 99]"]
  O2 --> I1
  O1 --> I2["['Hari', 91]"]
  O2 --> I2
```

Figure 5.10, top: `a` and `b` are aliases of one list, while `c` is a separate list. Bottom: the two outer lists are different, but they share both inner lists.

### Lists passed to functions
A list parameter is an alias of the caller's list, so a function *can* change it:

```python
def add_bonus(marks):
    for i in range(len(marks)):
        marks[i] = marks[i] + 5

class_marks = [60, 35, 72]
add_bonus(class_marks)
print(class_marks)       # changed by the function
```

```text
[65, 40, 77]
```

Assigning a new list to the parameter is different. The parameter `marks` is a local name (5.4); after the assignment it refers to the new list, and the caller's list is not touched:

```python
def reset(marks):
    marks = [0, 0, 0]        # the local name marks now refers to a NEW list

class_marks = [60, 35, 72]
reset(class_marks)
print(class_marks)           # unchanged
```

```text
[60, 35, 72]
```

So: changing an *element* changes the one list both names share; assigning a new list to the parameter does not.

::: {.example title="Finding the hottest day by index"}
`temps = [18, 21, 25, 23, 19, 26, 22]` holds a week's temperatures in Pokhara, starting on Sunday. Find the hottest day's name and its temperature, using indices and a loop (no `max()`).

1. **Keep day names in a parallel list** (same order), so one index gives a day and its temperature.
2. **Assume day 0 is hottest**: `best = 0`.
3. **Loop over indices 1 to 6**; if `temps[i] > temps[best]`, set `best = i`.
4. **Print both lists at index `best`.**

```python
temps = [18, 21, 25, 23, 19, 26, 22]
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

best = 0
for i in range(1, len(temps)):
    if temps[i] > temps[best]:
        best = i
print("Hottest:", days[best], temps[best])
```

```text
Hottest: Fri 26
```

5. **Check.** The largest value, 26, is at index 5. `days[5]` is "Fri".
:::

::: try
`queue = ["Asha", "Bikash", "Chandra", "Dipa", "Esha"]` is a queue at a bank counter. Step 1: the first person is `queue[0]`, which is `"Asha"`. Write the expressions for (a) the last person, using a negative index, (b) the third person, and (c) what happens with `queue[5]`.
:::

::: misconception
"`b = a` makes a copy of the list." It is tempting because `x = y` with numbers seems to copy. With lists, it gives a second name for the same list, so changing `b` also changes `a`. To get a separate list, use `list(a)`, `a[:]` or `a.copy()`; remember that these are shallow copies, so inner lists are still shared.
:::

::: keyidea
List elements are reached by index from 0 (or from −1 at the end), can be changed in place, and `b = a` creates an alias, not a copy.
:::

::: check
1. For a list of 8 elements, what are the first and last valid positive indices, and which negative index gives the first element?
2. Explain why `days[len(days)]` always raises `IndexError`.
3. After `x = [1, 2]`, `y = x`, `y[0] = 5`, what is `x`? Explain with the idea of aliasing.
:::

## 5.9 List Slicing
Indexing gives one element. But Ramesh wants the sales of the *last seven days*, or of every *second* day. A slice cuts out part of a list in one short expression.

::: definition
A **slice** is a new list made of a part of another list. You write it `lst[start:stop:step]`.

- `start`: the index where the slice begins (included). Default: the beginning.
- `stop`: the index where the slice ends (**not** included). Default: past the end.
- `step`: how many positions to move each time. Default: 1.
:::

In plain words: "start here, go up to but not including there, taking every step-th element."

```mermaid
%% caption: Figure 5.11 — The slice nums[1:4] takes indices 1, 2 and 3
flowchart LR
  A["0: 10"] --- B["1: 20"] --- C["2: 30"] --- D["3: 40"] --- E["4: 50"] --- F["5: 60"]
  B -.-> S["nums[1:4] = [20, 30, 40]"]
  C -.-> S
  D -.-> S
```

### Basic slices
```python
>>> nums = [10, 20, 30, 40, 50, 60]
>>> nums[1:4]
[20, 30, 40]
>>> nums[:-2]
[10, 20, 30, 40]
```

A useful rule: `stop - start` is the number of elements (when the step is 1 and start and stop are both inside the list, with start ≤ stop). `nums[1:4]` has 4 − 1 = 3 elements. Also, `nums[:k] + nums[k:]` always gives the whole list back.

### Using a step
```python
>>> nums = [10, 20, 30, 40, 50, 60]
>>> nums[::2]
[10, 30, 50]
>>> nums[1::2]
[20, 40, 60]
```

### Negative step and reversing
With a negative step, the slice moves from right to left. Then the default `start` is the last element and the default `stop` is "before the first element". So `[::-1]` gives the whole list reversed.

```python
>>> nums = [10, 20, 30, 40, 50, 60]
>>> nums[::-1]
[60, 50, 40, 30, 20, 10]
>>> nums[4:1:-1]
[50, 40, 30]
>>> nums
[10, 20, 30, 40, 50, 60]
```

The last line shows that the original list is unchanged. A slice is always a **new** list, so `nums[:]` makes a copy.

### Slices never raise IndexError
Unlike an index, a slice may go past the end; Python just stops at the end. A slice that selects nothing gives an empty list.

```python
>>> nums = [10, 20, 30, 40, 50, 60]
>>> nums[4:100]
[50, 60]
>>> nums[5:2]
[]
```

`nums[5:2]` is empty: moving right from index 5 never reaches index 2.

| Slice | Meaning | Result for `nums = [10, 20, 30, 40, 50, 60]` |
|---|---|---|
| `nums[a:b]` | from index a up to b − 1 | `nums[2:5]` → `[30, 40, 50]` |
| `nums[:b]` | the first b elements | `nums[:2]` → `[10, 20]` |
| `nums[a:]` | from index a to the end | `nums[4:]` → `[50, 60]` |
| `nums[-k:]` | the last k elements | `nums[-3:]` → `[40, 50, 60]` |
| `nums[::2]` | every second element | `[10, 30, 50]` |
| `nums[::-1]` | reversed copy | `[60, 50, 40, 30, 20, 10]` |
| `nums[:]` | full copy | `[10, 20, 30, 40, 50, 60]` |

::: {.interactive file="list-slicing.html"}
With `nums = [10, 20, 30, 40, 50, 60]`, predict `nums[-2:0:-2]`. Which index is the start, which way does the slice move, and is index 0 taken? Type `-2:0:-2` on the page and press Step to check.
:::

::: {.example title="Weekly reports from 14 days of sales"}
`sales` holds Ramesh's sales (in Rs hundreds) for 14 days. Find (a) the first week, (b) the last 3 days, (c) every Saturday (days 7 and 14, that is, indices 6 and 13), and (d) the second week in reverse order.

1. **First week**: indices 0 to 6, so `stop` is 7: `sales[:7]`.
2. **Last 3 days**: a negative start: `sales[-3:]`.
3. **Saturdays**: start at index 6, step 7: `sales[6::7]`.
4. **Week 2 reversed**: `sales[7:]`, then `[::-1]`.

```python
sales = [42, 39, 51, 48, 61, 55, 70, 44, 40, 52, 47, 63, 58, 75]
print("Week 1:", sales[:7])
print("Last 3 days:", sales[-3:])
print("Saturdays:", sales[6::7])
print("Week 2 reversed:", sales[7:][::-1])
print("Week 1 total:", sum(sales[:7]))
```

```text
Week 1: [42, 39, 51, 48, 61, 55, 70]
Last 3 days: [63, 58, 75]
Saturdays: [70, 75]
Week 2 reversed: [75, 58, 63, 47, 52, 40, 44]
Week 1 total: 366
```

5. **Check the total.** 42 + 39 + 51 + 48 + 61 + 55 + 70 = 366. (`sum()` is explained in 5.10.)
:::

::: try
`roll = [101, 102, 103, 104, 105, 106, 107, 108]` are roll numbers. Step 1: the first four students are `roll[:4]`, which is `[101, 102, 103, 104]`. Write the slices for (a) the last four, (b) every second student starting from 102, and (c) the whole list reversed. Give each result.
:::

::: misconception
"`nums[1:4]` includes the element at index 4." It is tempting because 4 is written in the slice. But `stop` is never included: `nums[1:4]` gives indices 1, 2 and 3 only. Think of `stop` as "stop *before* here".
:::

::: keyidea
`lst[start:stop:step]` makes a new list from `start` up to but not including `stop`, so `lst[::-1]` reverses and `lst[:]` makes a (shallow) copy, and the original list does not change.
:::

::: check
1. For `x = [5, 10, 15, 20, 25]`, give `x[1:3]`, `x[::-2]` and `x[10:]`.
2. Why does `x[10]` raise an error but `x[10:]` does not?
3. Which slice gives the last 7 elements of a list of 30 daily sales?
:::

## 5.10 Python in-built functions for Lists
At the month's end, Ramesh asks: how many days did we open? What were the best day, the worst day, the total? You could write a loop for each question, but Python has a ready-made function for each.

::: definition
An **in-built** (built-in) **function for lists** is a function that comes with Python, takes a list (or another iterable) as its argument, and returns information about it. It is called as `function(list)`.
:::

In plain words: these are ready-made tools; you hand the list to the tool and get an answer back.

### len, max, min and sum
```python
sales = [4200, 3900, 5100, 4800, 6100]
print(len(sales))              # number of elements
print(max(sales))              # largest
print(min(sales))              # smallest
print(sum(sales))              # total
print(sum(sales) / len(sales)) # average
```

```text
5
6100
3900
24100
4820.0
```

`sum()` works only for numbers. `max()` and `min()` need comparable elements and a non-empty list; `max([])` raises `ValueError`.

### sorted and reversed
`sorted(lst)` returns a **new** sorted list and leaves `lst` unchanged. `reverse=True` sorts from largest to smallest, and `key=` (5.6) sorts by a function's result. `reversed(lst)` gives the elements in reverse order, one by one; wrap it in `list()` to see them.

```python
marks = [56, 91, 38, 72]
print(sorted(marks))
print(sorted(marks, reverse=True))
print(marks)                       # unchanged
print(list(reversed(marks)))
```

```text
[38, 56, 72, 91]
[91, 72, 56, 38]
[56, 91, 38, 72]
[72, 38, 91, 56]
```

`list(x)` (5.7) makes a new list from any iterable; on a list, it makes a shallow copy (5.8).

### any and all
`any(lst)` returns `True` if **at least one** element is true; `all(lst)` returns `True` if **every** element is true. They are often used with a comprehension of conditions. (The number `0` counts as false; other numbers count as true.)

```python
marks = [56, 91, 38, 72]
print(any([m < 40 for m in marks]))    # did anyone fail?
print(all([m >= 35 for m in marks]))   # did everyone get at least 35?
```

```text
True
True
```

### enumerate
`enumerate(lst)` gives each element together with its index, as pairs `(index, element)`. In a `for` loop, unpack each pair into two variables. The optional `start=` sets the first number.

```python
toppers = ["Sita", "Hari", "Gita"]
for rank, name in enumerate(toppers, start=1):
    print(rank, name)
```

```text
1 Sita
2 Hari
3 Gita
```

| Function | Returns | Changes the list? | Example with `[3, 1, 2]` |
|---|---|---|---|
| `len(lst)` | number of elements | no | `3` |
| `max(lst)` | largest element | no | `3` |
| `min(lst)` | smallest element | no | `1` |
| `sum(lst)` | total of numbers | no | `6` |
| `sorted(lst)` | new sorted list | no | `[1, 2, 3]` |
| `list(x)` | new list from an iterable | no | `[3, 1, 2]` (a shallow copy) |
| `any(lst)` | `True` if any element is true | no | `True` |
| `all(lst)` | `True` if all elements are true | no | `True` |
| `enumerate(lst)` | (index, element) pairs | no | `(0, 3), (1, 1), (2, 2)` |
| `reversed(lst)` | elements in reverse order | no | `[2, 1, 3]` with `list()` |

::: {.example title="Class result analysis"}
The Python internal marks (out of 20) of 8 students are `[14, 18, 7, 12, 20, 9, 16, 11]`; 8 or more is a pass. Report the class size, highest, lowest and average, whether anyone failed, the top three marks, and which students need help.

1. **Class size, highest, lowest**: `len`, `max`, `min`.
2. **Average**: `sum(marks) / len(marks)`, rounded to 2 places.
3. **Anyone failed?** `any()` on the condition `m < 8` for every mark.
4. **Top three**: sort from highest with `sorted(..., reverse=True)` and slice `[:3]` (5.9).
5. **Who needs help?** `enumerate(marks, start=1)` gives each student's number with the marks.

```python
marks = [14, 18, 7, 12, 20, 9, 16, 11]
print("Students:", len(marks))
print("Highest:", max(marks), "Lowest:", min(marks))
print("Average:", round(sum(marks) / len(marks), 2))
print("Anyone failed?", any([m < 8 for m in marks]))
print("Top three:", sorted(marks, reverse=True)[:3])
for number, m in enumerate(marks, start=1):
    if m < 8:
        print("Student", number, "needs help:", m)
```

```text
Students: 8
Highest: 20 Lowest: 7
Average: 13.38
Anyone failed? True
Top three: [20, 18, 16]
Student 3 needs help: 7
```

6. **Check the average.** The total is 14 + 18 + 7 + 12 + 20 + 9 + 16 + 11 = 107, and 107 / 8 = 13.375, which `round()` gives as 13.38.
:::

::: try
`rain = [0, 12, 5, 0, 30, 8, 0]` is a week's rainfall in mm. Step 1: `sum(rain)` is 55. Find, with built-in functions only, (a) the wettest amount, (b) the average, rounded to 2 places, and (c) whether every day had some rain.
:::

::: misconception
"`sorted(marks)` sorts my list." It is tempting because the name says "sorted". But `sorted()` returns a **new** list and leaves `marks` unchanged. If you do not store or print the result, it is lost. To sort the list itself, use the method `marks.sort()` (5.11).
:::

::: keyidea
`len`, `max`, `min`, `sum`, `sorted`, `list`, `any`, `all`, `enumerate` and `reversed` answer common questions about a list in one call, and none of them changes the list.
:::

::: check
1. Write one expression for the average of a list `nums`. What goes wrong if `nums` is empty?
2. Explain the difference between `any()` and `all()` with one example each.
3. Why is `enumerate()` better than a separate counter variable when you need both the position and the value?
:::

## 5.11 List methods
Built-in functions *look at* a list. But a shop's stock list must also *change*: items arrive, sell out, get sorted. For this, every list carries its own tools, called methods.

::: definition
A **method** is a function that belongs to a value (an object) and is called with a dot: `value.method(arguments)`. For example, `stock.append("tea")` calls the method `append` of the list `stock`.

**In place** means "changing the original list itself", not making a new list.
:::

In plain words: you hand a list to a function, `len(stock)`; a method is attached to the list itself, `stock.append("tea")`.

### Adding elements: append, extend, insert
```python
stock = ["rice", "dal"]
stock.append("oil")              # add one element at the end
print(stock)
stock.extend(["salt", "tea"])    # add each element of another list
print(stock)
stock.insert(1, "sugar")         # insert at index 1; others move right
print(stock)
stock.append(["soap", "comb"])   # append adds the WHOLE list as one element
print(stock)
print(len(stock))
```

```text
['rice', 'dal', 'oil']
['rice', 'dal', 'oil', 'salt', 'tea']
['rice', 'sugar', 'dal', 'oil', 'salt', 'tea']
['rice', 'sugar', 'dal', 'oil', 'salt', 'tea', ['soap', 'comb']]
7
```

```mermaid
%% caption: Figure 5.12 — append adds one element; extend adds each element
flowchart LR
  A["[1, 2] then append([3, 4])"] --> B["[1, 2, [3, 4]]: length 3"]
  C["[1, 2] then extend([3, 4])"] --> D["[1, 2, 3, 4]: length 4"]
```

### Removing elements: remove, pop, clear
- `remove(x)` deletes the **first** element equal to `x`. If `x` is not there, it raises `ValueError`.
- `pop()` deletes the **last** element and **returns** it. `pop(i)` deletes and returns the element at index `i`.
- `clear()` deletes all elements, leaving `[]`.

```python
queue = ["Asha", "Bikash", "Chandra", "Bikash", "Dipa"]
queue.remove("Bikash")          # only the first "Bikash" goes
print(queue)
last = queue.pop()              # remove and return the last
print(last, queue)
first = queue.pop(0)            # remove and return index 0
print(first, queue)
queue.clear()
print(queue)
```

```text
['Asha', 'Chandra', 'Bikash', 'Dipa']
Dipa ['Asha', 'Chandra', 'Bikash']
Asha ['Chandra', 'Bikash']
[]
```

```python
>>> queue = ["Asha", "Dipa"]
>>> queue.remove("Hari")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: list.remove(x): x not in list
```

Similarly, `pop()` on an empty list raises `IndexError`. To avoid the `ValueError`, check first: `if "Hari" in queue: queue.remove("Hari")`.

### Searching: index and count
- `index(x)` returns the index of the **first** `x`; `ValueError` if it is missing.
- `count(x)` returns how many times `x` appears (0 if never).

```python
>>> votes = ["Ram", "Sita", "Ram", "Hari", "Ram"]
>>> votes.count("Ram")
3
>>> votes.count("Gita")
0
>>> votes.index("Hari")
3
```

### Ordering: sort and reverse
- `sort()` sorts the list **in place**, smallest first. Like `sorted()`, it accepts `reverse=True` and `key=`.
- `reverse()` reverses the order **in place** (no sorting).

Both return `None`.

```python
prices = [180, 60, 250, 120]
prices.sort()
print(prices)
prices.sort(reverse=True)
print(prices)
prices.reverse()
print(prices)
```

```text
[60, 120, 180, 250]
[250, 180, 120, 60]
[60, 120, 180, 250]
```

### copy
`copy()` returns a new list with the same elements: a shallow copy, not an alias (5.8). Inner lists, if any, are still shared.

```python
original = [1, 2, 3]
backup = original.copy()
original.append(4)
print(original, backup)
```

```text
[1, 2, 3, 4] [1, 2, 3]
```

### Summary of list methods
| Method | What it does | Changes the list? |
|---|---|---|
| `append(x)` / `extend(lst2)` | adds `x` / each element of `lst2` at the end | yes |
| `insert(i, x)` | puts `x` at index `i` | yes |
| `remove(x)` | deletes the first `x` | yes |
| `pop()` / `pop(i)` | deletes and returns the last / index-`i` element | yes |
| `clear()` | deletes all elements | yes |
| `index(x)` / `count(x)` | returns the position of the first `x` / how many `x` | no |
| `sort()` / `reverse()` | sorts / reverses in place, returns `None` | yes |
| `copy()` | returns a shallow copy | no |

### sort() versus sorted()
| Point | `lst.sort()` | `sorted(lst)` |
|---|---|---|
| Kind | list method | built-in function |
| Original list | changed (sorted in place) | not changed |
| Returns | `None` | a new sorted list |
| Works on | lists only | any iterable (list, string, range, …) |
| Options | `reverse=True`, `key=` | `reverse=True`, `key=` |
| Use when | you no longer need the old order | you need to keep the original order |

```python
>>> marks = [56, 91, 38]
>>> result = marks.sort()
>>> print(result)
None
>>> marks
[38, 56, 91]
>>> sorted("python")
['h', 'n', 'o', 'p', 't', 'y']
```

### Back to functions: the mutable default trap
Never use a list (or any mutable value) as a default parameter (5.3). The default is created **once**, when the function is defined, and every call that uses it shares that same list:

```python
def add_item(item, basket=[]):       # trap: one shared list
    basket.append(item)
    return basket

print(add_item("momo"))
print(add_item("tea"))               # "momo" is still there!

def add_item_safe(item, basket=None):
    if basket is None:               # a new list for each call
        basket = []
    basket.append(item)
    return basket

print(add_item_safe("momo"))
print(add_item_safe("tea"))
```

```text
['momo']
['momo', 'tea']
['momo']
['tea']
```

The safe version uses `None` as the default and makes a fresh list on each call.

::: {.example title="Managing a kirana shop's stock list"}
A *kirana* (small grocery) shop keeps its stock as a list. During the day: (1) noodles arrive, (2) biscuits and soap arrive, (3) salt sells out, (4) a customer buys the last item on the list, and the owner wants its name, (5) he wants an alphabetical list for the wall but must keep the original order for the shelf.

1. **One item** → `append()`.
2. **Several items** → `extend()`, so each becomes its own element.
3. **Sold out** → check with `in`, then `remove()`, avoiding `ValueError`.
4. **Last item bought** → `pop()` removes it *and* returns its name.
5. **Wall list, shelf order kept** → `sorted(stock)`, not `stock.sort()`.

```python
stock = ["rice", "salt", "dal", "oil"]
stock.append("noodles")
stock.extend(["biscuits", "soap"])
if "salt" in stock:
    stock.remove("salt")
print("Stock:", stock)

sold = stock.pop()
print("Sold:", sold)

wall = sorted(stock)
print("Wall list:", wall)
print("Shelf order:", stock)
print("Items:", len(stock), "| position of dal:", stock.index("dal"))
```

```text
Stock: ['rice', 'dal', 'oil', 'noodles', 'biscuits', 'soap']
Sold: soap
Wall list: ['biscuits', 'dal', 'noodles', 'oil', 'rice']
Shelf order: ['rice', 'dal', 'oil', 'noodles', 'biscuits']
Items: 5 | position of dal: 1
```
:::

::: try
`nums = [5, 3, 8, 3, 1]`. Step 1: after `nums.append(9)`, `nums` is `[5, 3, 8, 3, 1, 9]`. Continue in order: `nums.remove(3)`, then `x = nums.pop(1)`, then `nums.sort()`. What are `x` and `nums` at the end, and what does `nums.count(3)` return?
:::

### Classic list programs
These programs come up often in labs and exams. Each uses a loop instead of a ready-made function, to show the logic.

**1. Largest element and linear search.** A **linear search** checks the elements one by one, from the start, until it finds the target.

```python
def largest(lst):
    """Return the largest element without using max()."""
    big = lst[0]
    for x in lst[1:]:
        if x > big:
            big = x
    return big

def linear_search(lst, target):
    """Return the index of target in lst, or -1 if it is not there."""
    for i in range(len(lst)):
        if lst[i] == target:
            return i
    return -1

data = [34, 78, 12, 90, 56]
print(largest(data))
print(linear_search(data, 90), linear_search(data, 50))
```

```text
90
3 -1
```

**2. Sorting without sort(): bubble sort.** **Bubble sort** repeatedly compares each pair of neighbours and swaps them if they are in the wrong order. After each pass, the largest remaining value has "bubbled" to the end.

```python
def bubble_sort(lst):
    """Sort lst in place, smallest first, by bubble sort."""
    n = len(lst)
    for p in range(n - 1):                 # n - 1 passes
        for j in range(n - 1 - p):         # the last p are already in place
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]   # swap (5.8)

heights = [165, 152, 178, 160, 170]
bubble_sort(heights)
print(heights)
```

```text
[152, 160, 165, 170, 178]
```

::: misconception
"`marks = marks.sort()` stores the sorted list." It is tempting because many functions return their result. But `sort()` changes the list in place and returns `None`, so `marks` becomes `None` and the list is lost. Write `marks.sort()` alone, or `marks = sorted(marks)`.
:::

::: keyidea
List methods are called with a dot and most of them (`append`, `extend`, `insert`, `remove`, `pop`, `clear`, `sort`, `reverse`) change the list in place, while `index`, `count` and `copy` leave it unchanged.
:::

::: check
1. What is the difference between `lst.append([1, 2])` and `lst.extend([1, 2])`? Give the length change for each.
2. Which method both removes an element and gives it back? Write an example.
3. A program must print a sorted list of toppers but keep the original roll-number order. Which do you use, `sort()` or `sorted()`? Why?
:::

## Connections
This unit built on Unit 4: function bodies are full of `if`-`elif` chains and loops, `return` now sends values back to callers, and the `for` loop walks through lists. Unit 3's operators reappeared: `%` and `//` split numbers into digits, `+` and `*` join and repeat lists, and relational operators became the tests inside `filter()` and `any()`.

Unit 6 continues with three more collections. **Tuples** (previewed in 5.2 and in `*args`) are unchangeable lists, so indexing and slicing (5.8, 5.9) work on them too. **Dictionaries** (previewed with `**kwargs`) store *key: value* pairs. **Sets** store values without repeats. In Unit 7 you will save lists of numbers to files and read them back. Real programs are built the same way: small functions working on collections.

## Summary
- A function is defined with `def name(parameters):` and an indented body; defining it does not run it, calling it does.
- A function without `return` (or with a bare `return`) returns `None`; `return a, b` returns several values packed in a tuple.
- Functions give reuse (write once, call many times) and decomposition (small, testable parts).
- Arguments can be positional (by order), keyword (by name) or taken from a default; positional arguments come before keyword ones, and `*args` and `**kwargs` collect any extra arguments.
- A variable assigned inside a function is local; Python searches names in the order Local, Enclosing, Global, Built-in (LEGB), and a function can assign a new value to a global name only after `global` (changing a global list's elements does not need it).
- A recursive function calls itself on a smaller input and needs a base case; without one, Python raises `RecursionError` after the default limit of 1000 nested calls.
- `lambda parameters: expression` is a one-expression, nameless function, used mainly with `sorted(key=...)`, `map()` and `filter()`.
- A list is an ordered, mutable collection in `[ ]`; elements are accessed by index from 0, or from −1 at the end, and a wrong index raises `IndexError`.
- `lst[start:stop:step]` returns a new list without the `stop` element; `[::-1]` reverses and `[:]` makes a shallow copy (inner lists are shared), while `b = a` only makes an alias.
- Built-in functions such as `len`, `max`, `sum` and `sorted` do not change a list; most list methods (`append`, `remove`, `pop`, `sort`, …) change it in place, and `sort()` returns `None` while `sorted()` returns a new list.

## Key terms
| Term | Meaning |
|---|---|
| Function | a named block of code that does one task when called |
| Function definition | the code, starting with `def`, that creates a function |
| Built-in / user-defined function | one that comes with Python / one you write |
| Parameter | a name in a definition that receives a value |
| Argument | the value given to a function in a call |
| Return | send a value back to the caller and end the function |
| Caller | the line of code that calls a function |
| None | Python's "no value" value; returned when there is no `return` |
| Docstring | triple-quoted string at the start of a body, shown by `help()` |
| Reuse | writing code once and calling it many times |
| Decomposition | breaking a big problem into small functions |
| Tuple | an unchangeable ordered group in `( )` (Unit 6) |
| Unpacking | giving each value of a group its own variable: `a, b = 1, 2` |
| Positional argument | matched to a parameter by order |
| Keyword argument | written `name=value`, matched by name |
| Default parameter | has a value used when no argument is given |
| `*args` / `**kwargs` | collect extra positional / keyword arguments |
| Dictionary | *key: value* pairs in `{ }` (Unit 6) |
| Scope | the part of a program where a variable can be used |
| Local variable | created inside a function; exists only while it runs |
| Global variable | created outside all functions; readable everywhere |
| LEGB rule | name search order: Local, Enclosing, Global, Built-in |
| Recursion | solving a problem through a smaller copy of itself |
| Recursive function | a function that calls itself |
| Base case | the simplest input, answered directly; stops recursion |
| Recursive case | the call to itself with a smaller input |
| Call stack | the calls that have started but not finished |
| Recursion limit | the most nested calls allowed (1000 by default) |
| Lambda function | a one-line nameless function: `lambda x: expr` |
| Conditional expression | a one-line if: `a if condition else b` |
| List | an ordered, mutable collection in `[ ]` |
| Element | one value in a list |
| Mutable / immutable | can / cannot be changed after creation |
| Iterable | a value a `for` loop can go through item by item |
| List comprehension | `[expr for item in iterable if cond]` |
| Index / negative index | position from 0 / position from the end (−1 is last) |
| Aliasing | two names referring to the same object |
| Copy | a new, separate list with the same elements |
| Shallow copy | a new outer list whose inner lists are shared with the original |
| Deep copy | a copy that also copies the inner lists: `copy.deepcopy()` |
| Slice | part of a list as a new list: `lst[start:stop:step]` |
| In-built function for lists | a built-in that takes a list and reports on it |
| Method | a function belonging to a value, called with a dot |
| In place | changing the original list, not making a new one |
| Linear search | checking elements one by one from the start until the target is found |
| Bubble sort | sorting by repeatedly swapping neighbours that are in the wrong order |

## Practice questions

### Short answer
**Q1.** What is a function? Write the syntax of a function definition in Python. *[2 marks · Remember]*

**Q2.** Differentiate between a parameter and an argument with an example. *[2 marks · Understand]*

**Q3.** What is a lambda function? Write a lambda function that returns the cube of a number, and show one call. *[2 marks · Apply]*

**Q4.** Given `x = [10, 20, 30, 40, 50]`, write the output of `x[1:4]`, `x[::-1]`, `x[-2]` and `x[::2]`. *[2 marks · Apply]*

**Q5.** Differentiate between `append()` and `extend()` with an example. *[2 marks · Understand]*

**Q6.** What is a base case in recursion? What happens if a recursive function has no base case? *[2 marks · Understand]*

**Q7.** Predict the output and explain it: *[2 marks · Apply]*

```python
def show(n):
    print(n * 2)

r = show(5)
print(r)
```

**Q8.** After `students = [["Sita", 78], ["Hari", 91]]`, `c2 = students.copy()` and `c2[0][1] = 99`, what is `students`? Explain why. *[2 marks · Analyse]*

### Medium answer
**Q9.** Explain positional, keyword and default arguments, and `*args`, with one example each. *[5 marks · Understand]*

**Q10.** Explain local and global scope with an example. Why is the `global` keyword needed? *[5 marks · Apply]*

**Q11.** Write a recursive function to find the factorial of a number. Trace the call stack for `factorial(4)`. *[5 marks · Apply]*

**Q12.** Compare `sort()` and `sorted()`. Write a program that prints a list of marks from highest to lowest without changing the original list, and then sorts the original list in place. *[5 marks · Analyse]*

**Q13.** Write a recursive function and a loop-based function that both return the sum of the digits of a positive integer. Explain the role of the operators `%` and `//`. *[5 marks · Apply]* *(links Unit 3)*

### Long answer
**Q14.** What is a list? Explain how to create a list, access its elements with positive and negative indices, and slice it. Describe any six list methods with examples. *[10 marks · Understand]*

**Q15.** Explain the advantages of using functions. Write a program with separate functions to (a) return the total and percentage of five subjects' marks (each out of 100) and (b) return the division using `if`-`elif`-`else`: Distinction (80% or more), First (60% or more), Second (45% or more), Pass (40% or more) and Fail. Show the output for the marks 72, 65, 80, 58 and 90. *[10 marks · Create]* *(links Unit 4)*

### Application
**Q16.** A momo shop in Patan records 7 days of sales (Rs), from Sunday: `sales = [4200, 3900, 5100, 4800, 6100, 7200, 6600]`. (a) Write functions that return the total and the average. (b) Find the best day's name and amount. (c) Using `filter()` and a lambda, list the sales above the Rs 5000 target. (d) Print the sales from highest to lowest, keeping `sales` in day order. (e) The owner wrote `backup = sales` and then `sales.sort()`, and his backup was "destroyed". Explain why and fix it. Show the code and output, and justify your choice of tools. *[10 marks · Evaluate]*

## Answers

### Before you start
1. `range(2, 11, 4)` gives 2, 6, 10 (start at 2, add 4 each time, stop before 11). So it prints `2`, `6` and `10` on separate lines.
2. `5728 % 10` is `8` (the remainder, which is the last digit). `5728 // 10` is `572` (the quotient without the fraction, which removes the last digit).
3. `break` ends the whole loop at once; the program continues after the loop. `continue` skips only the rest of the current repetition and goes on to the next one.

### 5.1 Syntax and basics of a function
1. Defining a function (with `def`) only creates it and stores its code under a name; no line of the body runs. Calling it (writing its name with brackets, such as `greet()`) runs the body, and can be done many times.
2. It prints `None`. The function has no `return` statement, so it returns `None`. The local `x = 5` is never given back.
3. `return`. `print()` only shows the value on the screen and the caller receives `None`, so it cannot add VAT. `return` gives the value to the caller, which can store it and calculate with it.

**Your turn:**

```python
def area_of_room(length, breadth):
    """Return the area of a rectangular room in square feet."""
    return length * breadth

print(area_of_room(12, 10))
```

```text
120
```

### 5.2 Use of a function
1. Any two: reuse (the code is written once and called 60 times); easier to change (a rule change is made in one place); easier to read and test (each small function has a clear name and can be tested alone); fewer mistakes than copying code.
2. It returns one tuple, `(5, 10)`. The caller can unpack it: `a, b = f()`, so `a` is 5 and `b` is 10.
3. One line: `elif percent >= 60:` becomes `elif percent >= 65:` in `division()`. Every student's result is produced by calling this one function, so a change there applies everywhere.

**Your turn:**

```python
def grace(marks):
    """Add 5 grace marks to marks from 35 to 39."""
    if 35 <= marks <= 39:
        return marks + 5
    return marks

print(grace(37), grace(50))
```

```text
42 50
```

### 5.3 Parameters and Arguments in a function
1. Parameters: `l` and `b`. Argument: `5` only. `l` gets 5 by position; `b` gets no argument, so it takes its default value `1`.
2. Python fills parameters from the left by position. If a parameter with a default came before one without, a call such as `f(3)` could not tell which parameter 3 is for. So Python requires parameters without defaults first; `def f(a=1, b):` is a SyntaxError and `def f(a, b=1):` is correct.
3. `*args` (for example `def average(*marks):`), because it collects any number of positional arguments into a tuple; then `sum(marks) / len(marks)` works for 2 or 10 marks.

**Your turn:** `simple_interest(5000, years=3)` returns 5000 × 10 × 3 / 100 = `1500.0`. `simple_interest(5000, 8, 2)` returns 5000 × 8 × 2 / 100 = `800.0`.

```python
def simple_interest(principal, rate=10, years=1):
    return principal * rate * years / 100

print(simple_interest(5000), simple_interest(5000, years=3), simple_interest(5000, 8, 2))
```

```text
500.0 1500.0 800.0
```

### 5.4 The local and global scope of a variable
1. `cups` is a local variable of `make_tea()`. It exists only while the function runs and is removed when the function ends. In the main program, Python searches Local (none), Global and Built-in and finds no `cups`, so it raises `NameError`.
2. Because the function assigns to `visitors`, Python treats `visitors` as a local variable in the whole function. The right side `visitors + 1` then tries to read the local `visitors` before it has a value, so Python raises `UnboundLocalError`.
3. By LEGB, Python finds the global `len` before the built-in `len`, so `len("abc")` uses your variable. If it is not a function (for example `len = 5`), Python raises `TypeError` ("'int' object is not callable"). This is why you should not use built-in names for your variables.

**Your turn:** `140`. Each call adds 20 to the global `total`: 100 → 120 → 140.

### 5.5 Recursive functions
1. The base case is `n < 10` (a one-digit number), which returns `n` itself. Each call passes `n // 10`, which has one digit fewer, so the number gets shorter until only one digit is left.
2. It has no base case, so `f` calls itself for ever with smaller and smaller (then negative) numbers. After about 1000 nested calls, Python stops it with `RecursionError: maximum recursion depth exceeded`.
3. `factorial(3)` calls `factorial(2)`, which calls `factorial(1)`, which calls `factorial(0)`. `factorial(0)` returns 1 (base case). Then `factorial(1)` returns 1 × 1 = 1, `factorial(2)` returns 2 × 1 = 2, and `factorial(3)` returns 3 × 2 = 6.

**Your turn:**

```python
def count_down(n):
    if n == 0:              # base case
        print("Go!")
        return
    print(n)
    count_down(n - 1)       # smaller input

count_down(3)
```

```text
3
2
1
Go!
```

### 5.6 The lambda function
1. `double = lambda x: 2 * x`
2. `map()` applies a function to every item and gives all the results, for example `list(map(lambda m: m + 5, [45, 32]))` gives `[50, 37]`. `filter()` keeps only the items for which the function returns `True`, for example `list(filter(lambda m: m >= 40, [45, 32]))` gives `[45]`.
3. A lambda's body must be a single expression. A `for` loop is a statement, not an expression, so it is not allowed. (A list comprehension is an expression, but for anything longer, use `def`.)

**Your turn:**

```python
words = ["dal", "bhat", "tarkari", "achar"]
print(list(map(lambda w: len(w), words)))
print(list(filter(lambda w: len(w) > 4, words)))
```

```text
[3, 4, 7, 5]
['tarkari', 'achar']
```

### 5.7 Creating Lists
1. `['N', 'e', 'p', 'a', 'l']`: `list()` makes each character of the string a separate element.
2. `[0] * 3` repeats the list, giving `[0, 0, 0]` (three elements). `[0, 3]` is a list of two elements, 0 and 3.
3. `[n for n in range(1, 10) if n % 2 == 1]`, which gives `[1, 3, 5, 7, 9]`. (`list(range(1, 10, 2))` also works.)

**Your turn:** The last element is `70`.

```python
table = []
for i in range(1, 11):
    table.append(7 * i)
print(table)
print(table == [7 * i for i in range(1, 11)])
```

```text
[7, 14, 21, 28, 35, 42, 49, 56, 63, 70]
True
```

### 5.8 Accessing the elements of a List
1. First 0, last 7 (that is, 8 − 1). The first element is also index −8.
2. Indices go from 0 to `len(days) - 1`. `len(days)` is always one more than the last valid index, so it is always out of range.
3. `x` is `[5, 2]`. `y = x` does not copy the list; `x` and `y` are aliases (two names for one list), so the change made through `y` is seen through `x`.

**Your turn:** (a) `queue[-1]` is `"Esha"`. (b) `queue[2]` is `"Chandra"`. (c) `queue[5]` raises `IndexError: list index out of range`, because the 5 elements have indices 0 to 4.

### 5.9 List Slicing
1. `x[1:3]` is `[10, 15]`; `x[::-2]` is `[25, 15, 5]`; `x[10:]` is `[]`.
2. An index must name an existing element, and there is no element at index 10, so `x[10]` raises `IndexError`. A slice simply stops at the end of the list; when the start is past the end, the slice is empty, so there is no error.
3. `sales[-7:]`.

**Your turn:** (a) `roll[-4:]` (or `roll[4:]`) gives `[105, 106, 107, 108]`. (b) `roll[1::2]` gives `[102, 104, 106, 108]`. (c) `roll[::-1]` gives `[108, 107, 106, 105, 104, 103, 102, 101]`.

### 5.10 Python in-built functions for Lists
1. `sum(nums) / len(nums)`. If `nums` is empty, `len(nums)` is 0, so Python raises `ZeroDivisionError` (division by zero). Check `if len(nums) > 0:` first.
2. `any()` is `True` if at least one element is true: `any([m < 40 for m in [56, 38]])` is `True` (one student scored below 40). `all()` is `True` only if every element is true: `all([m >= 40 for m in [56, 38]])` is `False`.
3. `enumerate()` gives the index and the value together in each repetition, so you do not need to create, update and remember to increase a separate counter. The code is shorter and avoids off-by-one mistakes. It also lets you start counting at 1 with `start=1`.

**Your turn:** (a) `max(rain)` is `30`. (b) `round(sum(rain) / len(rain), 2)` is `7.86` (55 / 7 = 7.857…). (c) `all(rain)` is `False`, because some days have 0 mm, and 0 counts as false.

### 5.11 List methods
1. `append([1, 2])` adds the whole list as **one** element, so the length grows by 1 and the last element is `[1, 2]`. `extend([1, 2])` adds each element separately, so the length grows by 2.
2. `pop()`. Example: `queue = ["Asha", "Dipa"]`, `last = queue.pop()` gives `last` = `"Dipa"` and `queue` = `["Asha"]`.
3. `sorted()`. It returns a new sorted list for printing and leaves the original list in roll-number order. `sort()` would change the original order.

**Your turn:** `x` is `8` and `nums` is `[1, 3, 5, 9]`; `nums.count(3)` is `1`.

```python
nums = [5, 3, 8, 3, 1]
nums.append(9)
nums.remove(3)       # [5, 8, 3, 1, 9]: only the first 3 goes
x = nums.pop(1)      # removes 8
nums.sort()
print(x, nums, nums.count(3))
```

```text
8 [1, 3, 5, 9] 1
```

### Practice questions
**Q1.** A function is a named block of code that does one task and runs only when it is called. Syntax:

```text
def function_name(parameters):
    """docstring"""
    statements
    return value
```

`def` starts the definition, the parameters are in brackets, the header ends with `:`, and the body is indented.

**Q2.** A parameter is the name written in the function definition; an argument is the actual value passed in the call. In `def square(n): return n * n` and the call `square(4)`, `n` is the parameter and `4` is the argument.

**Q3.** A lambda function is a small, nameless function written in one line with the keyword `lambda`; its body is one expression whose value is returned automatically. `cube = lambda x: x ** 3`, then `print(cube(3))` prints `27`.

**Q4.** `x[1:4]` → `[20, 30, 40]`; `x[::-1]` → `[50, 40, 30, 20, 10]`; `x[-2]` → `40`; `x[::2]` → `[10, 30, 50]`.

**Q5.** `append(x)` adds `x` as one element at the end; `extend(lst2)` adds each element of `lst2` separately. With `a = [1, 2]`: `a.append([3, 4])` gives `[1, 2, [3, 4]]` (length 3), while `a.extend([3, 4])` gives `[1, 2, 3, 4]` (length 4).

**Q6.** The base case is the simplest input that a recursive function answers directly, without calling itself; it stops the recursion (for factorial, `if n == 0: return 1`). Without a base case, the function calls itself again and again until the recursion limit (1000 by default) is passed, and Python raises `RecursionError`.

**Q7.** Output:

```text
10
None
```

`show(5)` prints `10` (5 × 2). The function has no `return` statement, so it returns `None`; `r` is `None` and the second `print` shows `None`.

**Q8.** `students` becomes `[['Sita', 99], ['Hari', 91]]`. `copy()` makes a shallow copy: `c2` is a new outer list, but `c2[0]` and `students[0]` are the same inner list, so changing `c2[0][1]` changes `students` too.

**Q9.** Marking points:

- Positional arguments: matched by order; example (1)
- Keyword arguments: `name=value`, matched by name, order free, must come after positional arguments; example (1)
- Default arguments: value in the definition used when no argument is given; must come after non-default parameters; example (1.5)
- `*args`: collects any number of extra positional arguments into a tuple; example (1.5)

Model answer: Arguments are the values given to a function when it is called; they are matched to the parameters of the definition in several ways.

*Positional arguments* are matched by order: the first argument goes to the first parameter. With `def intro(name, city): print(name, "lives in", city)`, the call `intro("Sita", "Pokhara")` prints `Sita lives in Pokhara`. Swapping the arguments swaps the meaning.

*Keyword arguments* are written `parameter=value` and matched by name, so their order does not matter: `intro(city="Butwal", name="Ram")` prints `Ram lives in Butwal`. Positional arguments must come before keyword ones; `intro(name="Gita", "Dharan")` is a SyntaxError.

*Default arguments* use a value written in the definition when the caller gives none. With `def bus_fare(km, student=False):`, `bus_fare(10)` uses `student=False`, while `bus_fare(10, True)` overrides it. Parameters with defaults must come after those without.

*`*args`* collects any number of extra positional arguments into a tuple:

```python
def total(*prices):
    s = 0
    for p in prices:
        s = s + p
    return s

print(total(180, 60), total(120, 150, 90, 40))
```

```text
240 400
```

**Q10.** Marking points:

- Scope defined; local variable: created inside a function, exists only while it runs (1)
- Global variable: created outside all functions, readable everywhere (1)
- Example showing that assignment inside a function creates a local variable and leaves the global unchanged (1)
- `global` keyword: needed to assign a new value to a global name inside a function; without it, `UnboundLocalError` (1)
- Example with `global` and correct output (1)

Model answer: The scope of a variable is the part of a program where it can be used. A *local variable* is created inside a function (parameters are local too). It exists only while the function runs and cannot be used outside it. A *global variable* is created in the main program, outside all functions, and can be read anywhere in the file. Python looks up a name in the order Local, Enclosing, Global, Built-in (LEGB).

If a function *assigns* to a name, Python makes a new local variable, even when a global has the same name:

```python
count = 10

def change():
    count = 99
    print("Inside:", count)

change()
print("Outside:", count)
```

```text
Inside: 99
Outside: 10
```

To assign a new value to a global variable inside a function, we must declare it with `global`. (Changing a global list's elements, e.g. with `append()`, does not need it.) Otherwise a line such as `visitors = visitors + 1` makes `visitors` local, and reading it before it has a value raises `UnboundLocalError`.

```python
visitors = 0

def new_visitor():
    global visitors
    visitors = visitors + 1

new_visitor()
new_visitor()
print("Visitors:", visitors)
```

```text
Visitors: 2
```

Globals should be used rarely; passing values in as parameters and out with `return` keeps functions easy to test.

**Q11.** Marking points:

- Correct recursive function with base case `n == 0` returning 1 (2)
- Recursive case `n * factorial(n - 1)` explained (1)
- Trace of calls going down to `factorial(0)` (1)
- Returned values going back up: 1, 1, 2, 6, 24 (1)

Model answer:

```python
def factorial(n):
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case

print(factorial(4))
```

```text
24
```

The function uses the rule $n! = n \times (n-1)!$ with $0! = 1$. The base case `n == 0` returns 1 without calling itself, and each recursive call uses `n - 1`, which moves towards 0.

Trace of the call stack for `factorial(4)` (each call waits on the stack for the one below it):

| Step | Call on top of stack | Waiting to compute |
|---|---|---|
| 1 | `factorial(4)` | 4 × factorial(3) |
| 2 | `factorial(3)` | 3 × factorial(2) |
| 3 | `factorial(2)` | 2 × factorial(1) |
| 4 | `factorial(1)` | 1 × factorial(0) |
| 5 | `factorial(0)` | base case: returns 1 |

Then the calls return in reverse order: `factorial(1)` returns 1 × 1 = 1, `factorial(2)` returns 2 × 1 = 2, `factorial(3)` returns 3 × 2 = 6, and `factorial(4)` returns 4 × 6 = 24.

**Q12.** Marking points:

- `sort()` is a list method, sorts in place, returns `None` (1)
- `sorted()` is a built-in function, returns a new list, original unchanged, works on any iterable (1)
- Both accept `reverse=True` and `key=` (1)
- Correct program using `sorted(..., reverse=True)` and then `sort()`, with output (2)

Model answer:

| Point | `lst.sort()` | `sorted(lst)` |
|---|---|---|
| Kind | method of a list | built-in function |
| Original list | changed in place | unchanged |
| Returns | `None` | a new sorted list |
| Works on | lists only | any iterable |
| Options | `reverse=True`, `key=` | `reverse=True`, `key=` |

Use `sorted()` when the original order must be kept, and `sort()` when it is no longer needed. A common error is `marks = marks.sort()`, which makes `marks` equal to `None`.

```python
marks = [56, 91, 38, 72, 65]
print("Highest first:", sorted(marks, reverse=True))
print("Original:", marks)
marks.sort()
print("After sort():", marks)
```

```text
Highest first: [91, 72, 65, 56, 38]
Original: [56, 91, 38, 72, 65]
After sort(): [38, 56, 65, 72, 91]
```

**Q13.** Marking points:

- Role of `%` (last digit) and `//` (remove last digit) explained with an example (1)
- Recursive function with correct base case (1.5)
- Loop-based function with correct `while` loop (1.5)
- Correct output for a test number (1)

Model answer: For a positive integer `n`, `n % 10` is the remainder after dividing by 10, which is the last digit, and `n // 10` is floor division, which removes the last digit. For 5728: `5728 % 10` is 8 and `5728 // 10` is 572. Repeating this visits every digit.

```python
def sum_digits_rec(n):
    if n < 10:                              # base case: one digit
        return n
    return n % 10 + sum_digits_rec(n // 10)

def sum_digits_loop(n):
    total = 0
    while n > 0:
        total = total + n % 10              # add the last digit
        n = n // 10                         # remove it
    return total

print(sum_digits_rec(5728), sum_digits_loop(5728))
print(sum_digits_rec(90817), sum_digits_loop(90817))
```

```text
22 22
25 25
```

The recursive version reduces the problem to a number with one digit fewer until one digit is left. The loop version repeats the same two steps until `n` becomes 0. Both give 5 + 7 + 2 + 8 = 22.

**Q14.** Marking points:

- Definition: ordered, mutable collection in `[ ]`; elements of any type (1)
- Creating: literal, empty list, `list()` from a string or `range()`, comprehension or `append()` in a loop (2)
- Indexing: from 0, negative from −1, `IndexError` (2)
- Slicing: `[start:stop:step]`, stop excluded, `[::-1]`, new list (2)
- Six methods correctly explained with examples (0.5 each, 3)

Model answer: A list is an ordered, mutable (changeable) collection of values written in square brackets and separated by commas. Its elements may be of any type, and a list may even contain other lists.

*Creating a list.* We can write the elements directly, `sales = [4200, 3900, 5100]`, or make an empty list `[]`. The function `list()` makes a list from any iterable: `list("momo")` gives `['m', 'o', 'm', 'o']` and `list(range(1, 6))` gives `[1, 2, 3, 4, 5]`. A list can also be built in a loop with `append()`, or with a list comprehension such as `[n * n for n in range(1, 6)]`, which gives `[1, 4, 9, 16, 25]`.

*Accessing elements.* Each element has an index starting from 0. For `days = ["Sun", "Mon", "Tue", "Wed", "Thu"]`, `days[0]` is `'Sun'` and `days[3]` is `'Wed'`. Negative indices count from the end: `days[-1]` is `'Thu'`. An index outside 0 to `len(days) - 1` (or −1 to −5) raises `IndexError: list index out of range`. Because lists are mutable, `days[0] = "Sunday"` changes an element.

*Slicing.* `lst[start:stop:step]` returns a new list from `start` up to but not including `stop`. For `nums = [10, 20, 30, 40, 50, 60]`: `nums[1:4]` is `[20, 30, 40]`, `nums[:3]` is `[10, 20, 30]`, `nums[-2:]` is `[50, 60]`, `nums[::2]` is `[10, 30, 50]` and `nums[::-1]` is `[60, 50, 40, 30, 20, 10]`. The original list does not change, and a slice past the end gives no error.

*Six list methods.*

```python
stock = ["rice", "dal"]
stock.append("oil")             # add one element at the end
stock.extend(["salt", "tea"])   # add each element of a list
stock.insert(1, "sugar")        # insert at index 1
stock.remove("salt")            # delete the first "salt"
last = stock.pop()              # delete and return the last element
print(stock, last)
stock.sort()                    # sort in place
print(stock)
```

```text
['rice', 'sugar', 'dal', 'oil'] tea
['dal', 'oil', 'rice', 'sugar']
```

`append(x)` adds one element at the end; `extend(lst2)` adds every element of another list; `insert(i, x)` places `x` at index `i`; `remove(x)` deletes the first `x` (`ValueError` if missing); `pop()` deletes and returns the last element (or `pop(i)` the one at index `i`); `sort()` sorts the list in place and returns `None`. Others: `count(x)`, `index(x)`, `reverse()`, `clear()`, `copy()`.

**Q15.** Marking points:

- Advantages of functions: reuse, decomposition, readability, one place to change, testing, teamwork (any four, 3)
- Function returning total and percentage as two values (2)
- Function returning division with a correct `if`-`elif`-`else` order (2)
- Main program calling the functions with unpacking (1.5)
- Correct output (1.5)

Model answer: A function is a named block of code that does one task and runs when called. Functions give *reuse*: code written once is called many times, for every student. They give *decomposition*: a big task such as a marksheet is split into small parts (total, percentage, division), each easy to understand. Good names make the program *readable*. A rule change, such as a new division limit, is made in *one place*. Each function can be *tested* alone, and different people can write different functions.

```python
def total_and_percentage(marks):
    """Return the total and percentage of marks out of 100 each."""
    total = sum(marks)
    percent = total / (len(marks) * 100) * 100
    return total, percent

def division(percent):
    """Return the division for a percentage."""
    if percent >= 80:
        return "Distinction"
    elif percent >= 60:
        return "First"
    elif percent >= 45:
        return "Second"
    elif percent >= 40:
        return "Pass"
    else:
        return "Fail"

marks = [72, 65, 80, 58, 90]
total, percent = total_and_percentage(marks)
print("Total:", total)
print("Percentage:", percent)
print("Division:", division(percent))
```

```text
Total: 365
Percentage: 73.0
Division: First
```

Explanation: `total_and_percentage()` returns two values, which Python packs into a tuple; the main program unpacks them into `total` and `percent`. The total is 72 + 65 + 80 + 58 + 90 = 365 out of 500, so the percentage is 365 / 500 × 100 = 73.0. In `division()`, the conditions are tested from the highest limit down; 73.0 is not ≥ 80 but is ≥ 60, so the result is "First". The order matters: if `percent >= 40` were tested first, every passing student would get "Pass".

**Q16.** Marking points:

- (a) Functions for total and average using `sum()` and `len()`, returning values (2)
- (b) Best day using `max()` and `index()` with a parallel list of day names (2)
- (c) `filter()` with a correct lambda, wrapped in `list()` (2)
- (d) `sorted(..., reverse=True)` chosen, with the reason that `sales` keeps its order (2)
- (e) Aliasing explained (`backup = sales` is the same list); fix with `sales.copy()`, `list(sales)` or `sales[:]` (2)

Model answer:

```python
sales = [4200, 3900, 5100, 4800, 6100, 7200, 6600]
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

def total(lst):
    return sum(lst)

def average(lst):
    return round(sum(lst) / len(lst), 2)

print("Total:", total(sales), "Average:", average(sales))

best = max(sales)
print("Best day:", days[sales.index(best)], best)

above = list(filter(lambda s: s > 5000, sales))
print("Above target:", above)

print("Highest first:", sorted(sales, reverse=True))
print("Day order kept:", sales)

backup = sales.copy()          # a (shallow) copy, not an alias
sales.sort()
print("Backup safe:", backup)
```

```text
Total: 37900 Average: 5414.29
Best day: Fri 7200
Above target: [5100, 6100, 7200, 6600]
Highest first: [7200, 6600, 6100, 5100, 4800, 4200, 3900]
Day order kept: [4200, 3900, 5100, 4800, 6100, 7200, 6600]
Backup safe: [4200, 3900, 5100, 4800, 6100, 7200, 6600]
```

Justification. (a) Small functions that *return* values can be reused for any week; `sum()` and `len()` avoid writing loops. The average is 37900 / 7 = 5414.285…, rounded to 5414.29. (b) `max()` finds the best amount; `index()` gives its position, and the same index in the parallel list `days` gives "Fri". (c) `filter()` with `lambda s: s > 5000` keeps exactly the days that beat the target, in day order. (d) `sorted()` returns a new list, so `sales` stays in day order, which part (b) needs; `sales.sort()` would destroy that order. (e) `backup = sales` does not copy: both names refer to one list (aliasing), so `sales.sort()` also "sorted the backup", and the day order was lost. `sales.copy()` (or `list(sales)` or `sales[:]`) creates a separate list, which `sort()` does not touch.

## Further reading
- Allen Downey, *Think Python* (Green Tea Press): the chapters on functions, "Fruitful functions" (return values and recursion) and "Lists" (indexing, slicing, methods, aliasing).
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapters on functions (arguments, scope, lambda, `map()` and `filter()`) and on sequences, including lists.
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapters on lists and on designing with functions, including recursion.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapters on functions and on lists.
- The official Python Tutorial at docs.python.org, sections "Defining Functions" and "More on Lists" (including list comprehensions).
