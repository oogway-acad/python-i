# Unit 5: Functions and Lists — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 5.1 Defining a function | 75 min | Medium | believing `print()` gives the value back | Electricity bill function that returns |
| 5.2 Why use functions | 45 min | Easy | "functions only for repeated code" | Marksheet from small functions |
| 5.3 Parameters and arguments | 60 min | Medium | order rules for keyword and default | Interest function with defaults |
| 5.4 Local and global scope | 60 min | Hard | `global` only needed to *assign* | Trace and fix a scope program |
| 5.5 Recursion | 90 min | Hard | the waiting calls on the stack | Trace `factorial(4)`; recursive digit sum |
| 5.6 lambda | 30 min | Medium | `key=len` vs `key=len()` | Sort and filter a sales list |
| 5.7 Creating lists | 25 min | Easy | thinking a list holds one type | Build a list by loop and comprehension |
| 5.8 Indexing and aliasing | 45 min | Hard | `b = a` is not a copy | Explain a shared-list bug |
| 5.9 Slicing | 25 min | Medium | `stop` is not included | Slices of 14 days of sales |
| 5.10 Built-in list functions | 25 min | Easy | `sorted(marks)` alone changes nothing | Class result analysis |
| 5.11 List methods | 60 min | Medium | `marks = marks.sort()` gives `None` | Kirana stock list; `sort()` vs `sorted()` |

**Needs from before:** Unit 4 (`if`-`elif`, loops, `range()`, first look at `return`), Unit 3 (`%`, `//`, relational operators), Unit 2 (types, `print()`), Unit 1 (docstrings and `help()`). **Sets up:** Unit 6 (tuples, sets, dictionaries, previewed by `return a, b`, `*args` and `**kwargs`) and Unit 7 (saving lists to files).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1 Defining a function

*75 min · Session 1 and start of Session 2 · Medium*

::: keyidea
A function is defined once with `def`, runs each time it is called, and gives a value back with `return`. With no `return`, it gives back `None`.
:::

**Open with.** Ramesh's momo shop in Patan: a bill for every table and a total for every day. Copying ten lines per table means one mistake to fix in many places. A function is a recipe card: write once, follow every time.

**Board example.** Label the parts of `def momo_bill(plates, price):` (name, parameters, colon, indented body, `return`). Run `greet()` twice and `momo_bill(3, 180)` live; walk Figure 5.2: `3`, `180` go in, `540` comes back. Then `bill_print` vs `bill_return`: students predict `y` before you run it (`360`, then `y is None`).

**Ask the class.**

1. ConcepTest 1: `def double(n): print(n * 2)`, then `x = double(4)` and `print(x + 1)`. → **`8`, then a `TypeError`**. "`8` then `9`" means they think `print()` gives the value back; "a `TypeError` only" means they think errors are found before any line runs.
2. "`def f(): x = 5`, then `print(f())`?" → **`None`**. Anything else: they think the last value is returned by itself.
3. "The caller must add VAT to the result. `print()` or `return`?" → **`return`**. You can only add VAT to a value that comes back.

::: misconception
"My function printed the answer, so it returned it." Use the shop picture: `print()` is the shopkeeper *saying* the price; `return` is *handing you a written slip*. Always ask "what does the caller get?" and check with `x = f(...)`, `print(x)`.
:::

**Check before moving on.** "What does `print(bill_print(2, 180))` show?" (`360`, then `None`)

**Assign.**

- **Easy:** Practice Q1, Q7.
- **Core:** The electricity bill worked example: `electricity_bill(units)` (first 20 units Rs 4, above 20 Rs 7) with a docstring, *returning* the bill; test 15, 20 and 50 units and check 50 by hand. *Rubric: returns, not prints (2), correct `if`/`else` (2), docstring (1), hand check matches 290 (1).*
- **Stretch:** 5.1 "Your turn": `area_of_room(length, breadth)` with a docstring; show `help()` output, then change `return` to `print` and explain the `TypeError` from `area_of_room(12, 10) + 5`.

**Use.** Notes 5.1, Figure 5.2 · Exam: Q1, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2 Why use functions

*45 min · Session 2 · Easy*

::: keyidea
Functions let you write each job once (**reuse**) and split a big problem into small, named, testable parts (**decomposition**).
:::

**Open with.** A marksheet for 60 students: total, percentage, division for each. Without functions you copy the lines 60 times, and if "First division" changes, you fix every copy.

**Board example.** Draw Figure 5.3: `report()` calls `percentage()` and `division()`. Students type and run the marksheet example (Sita 84.33 Distinction, Hari 55.0 Second division, Gita 35.33 Fail). Check Hari by hand: 165 / 300 × 100 = 55.0. Then `return total, average` at `>>>`: `(240, 80.0)`, and `t, avg = total_and_average(70, 85, 85)`.

**Ask the class.**

1. "`def f(): return 5, 10` and `a, b = f()`. What is `b`?" → **`10`**. Confusion here means unpacking needs another example.
2. "The college moves 'First division' from 60% to 65%. How many lines change?" → **one, inside `division()`**. If they say "one per student", they have not seen that every call reuses one definition.
3. "Code used only once: worth a function?" → **yes**: `division(p)` tells the reader *what* happens without the *how*. "No" is the misconception below.

::: misconception
"Functions are only useful when code is repeated." Show `report()`: it is called with different data, but even a one-time job is easier to read and test as a named function. Decomposition alone is reason enough.
:::

**Check before moving on.** "Give one reason to write a function for code that is used only once." (readability: the name says what it does; it can be tested alone)

**Assign.**

- **Easy:** 5.2 "Your turn": `grace(marks)` adds 5 for marks 35 to 39; give `grace(37)` and `grace(50)` (42, 50).
- **Core:** Practice Q15: total and percentage function, division function with `if`-`elif`-`else`, output for 72, 65, 80, 58, 90. *Rubric (10): four advantages (3), total and percentage returned as two values (2), division order correct (2), main program unpacks (1.5), correct output (1.5).*
- **Stretch:** Call `grace()` from `report()` before the percentage is worked out, and show one student whose division changes.

**Use.** Notes 5.2, Figure 5.3, benefits table · Exam: Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3 Parameters and arguments

*60 min · Session 3 · Medium*

::: keyidea
**Parameters** are names in the definition; **arguments** are values in the call. They are matched by position, by keyword, or taken from a default; `*args` and `**kwargs` collect any extra ones.
:::

**Open with.** Board language: *parameter = the box in the `def` line; argument = what you put in it.* A bus fare needs the distance, and sometimes "is a student". Must the caller always give both, and in what order?

**Board example.** `intro("Sita", "Pokhara")` vs `intro("Pokhara", "Sita")`: no error, wrong meaning. `bus_fare(10)`, `bus_fare(10, True)`, `bus_fare(10, student=True)` → 40, 22, 22; draw Figure 5.4. Then `tea_order()` four ways: `tea_order(price=40, cups=2)` gives `(80, 'with sugar')`. Show `total(*prices)`: `prices` is a tuple; do not teach tuples yet.

**Ask the class.**

1. "`def area(l, b=1): return l * b`. What are `area(b=3, l=4)` and `area(5)`?" → **12 and 5**. Wrong answers mean keyword matching by name is not clear yet.
2. "Why is `def f(a=1, b):` an error?" → **defaults must come after parameters without defaults**. Students who are unsure should type it and read the error.
3. "`average(...)` must work for 2 marks or 10 marks. Which kind of parameter?" → **`*args`**, which collects any number of positional arguments.

::: misconception
"A keyword argument can come anywhere in the call." Have everyone type `intro(name="Gita", "Dharan")` and read the `SyntaxError: positional argument follows keyword argument`. Rule: positional first, then keyword.
:::

**Check before moving on.** "In `area(5)`, name the parameters and the argument. What is `b`?" (parameters `l`, `b`; argument `5`; `b` is 1)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** 5.3 "Your turn": `simple_interest(principal, rate=10, years=1)`; give `simple_interest(5000)`, `simple_interest(5000, years=3)` and `simple_interest(5000, 8, 2)` (500.0, 1500.0, 800.0). *Rubric: correct defaults (2), returns, not prints (1), three results right (3).*
- **Stretch:** Practice Q9: one example each of positional, keyword, default and `*args`, with output.

**Use.** Notes 5.3, Figure 5.4, order-of-parameters table · Exam: Q2, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4 Local and global scope

*60 min · Session 4 · Hard*

::: keyidea
A variable **assigned** inside a function is local to it. Python looks up names Local, Enclosing, Global, Built-in (LEGB); a function may assign to a global name only after `global`.
:::

**Open with.** A local is a note on one classroom's whiteboard, wiped after class; a global is the college notice board every room reads. Run `make_tea()`, then `print(cups)`: `NameError`.

**Board example.** Two boxes, "global" and "inside `interest()`". Trace `rate = 5`, `interest(1000)` with local `rate = 8`: `80.0`, then `5`. Students place each name first. Then `global visitors` (output 3), the same without it (`UnboundLocalError`), and `orders.append("momo")`, no `global` needed. End: Figure 5.5, `outer()`/`inner()`.

**Ask the class.**

1. ConcepTest 2: `add("tea")` appends to global `orders`, `reset()` does `orders = []`; `print(orders)`? → **`['momo', 'tea']`**. `[]`: thinks inner assignment changes the global; "error, `add()` needs `global`": thinks *any* change needs `global`.
2. "`n = 10`, `def g(): n = 99`, `g()`, `print(n)`?" → **10**. 99 is the misconception below.
3. "A global named `len`, then `len("abc")`?" → **global (G) is found before built-in (B)**, so your variable is called; if not a function, `TypeError`.

::: misconception
"Changing a same-name variable inside changes the outside." Separate the *name tag* from the *box*: `global` answers "may this function move the tag?"; `append()` fills the box without moving the tag. Python decides "local or not" for the whole function before running it.
:::

**Check before moving on.** "Does `def add(x): orders.append(x)` need `global orders`?" (No; the name is not assigned)

**Assign.**

- **Easy:** 5.4 "Your turn" (`add_bonus` with `global total`, called twice: prints 140).
- **Core:** Practice Q10: local and global; one example where assignment leaves the global unchanged, one with `global`. *Rubric (5): scope and local (1), global (1), local-assignment example (1), why `global` / `UnboundLocalError` (1), `global` example with output (1).*
- **Stretch:** Predict, then test, the `rate` program with `global rate` first in `interest()`.

**Use.** Notes 5.4, Figure 5.5, local/global table · Interactive: Function calls and scope · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.5 Recursion

*90 min · Session 5 and first half of Session 6 · Hard*

::: keyidea
A recursive function calls itself on a **smaller** input; its **base case** stops the calls. Without one, Python raises `RecursionError` after the limit of 1000 nested calls.
:::

**Open with.** Two mirrors facing each other. Write $n! = n \times (n-1)!$ on the board: that sentence is already a recursive rule.

**Board example.** `factorial` with the base case `n == 0` and the recursive case `n * factorial(n - 1)`. Draw Figure 5.6: five waiting calls, then returns 1, 1, 2, 6, 24. In Session 6, run the tracing version from the teacher guide so the indentation shows the stack grow and shrink; then `forever(1)` and `sys.getrecursionlimit()`.

**Ask the class.**

1. ConcepTest 3: `show(3)` prints `n`, calls `show(n - 1)`, prints `n` again. → **`3 2 1 1 2 3`**. `3 2 1` means they think a call ends when it calls itself; `3 2 1 0 0 1 2 3` means they forgot the base case returns before any `print`.
2. "What goes wrong with `def f(n): return n * f(n - 1)`?" → **no base case: `RecursionError`**.
3. "In `sum_digits`, what is the base case?" → **`n < 10` (one digit)**; each call uses `n // 10`, which has one digit fewer.

::: misconception
"The base case is optional; it will stop by itself." Two checks for every recursive function: "Is there an `if` that returns without calling?" and "Does every call get closer to it?"
:::

**In-class activity (13 min, Human call stack).** Five volunteers hold cards `factorial(4)` to `factorial(0)` and stand while waiting. `factorial(0)` says 1 and sits; each then multiplies, says its value and sits. The class writes calls (4 to 0) and returns (1, 1, 2, 6, 24).

**Check before moving on.** "Write the calls and returns for `sum_digits(472)`." (2 + sum_digits(47), 7 + sum_digits(4), 4; total 13)

**Assign.**

- **Easy:** Practice Q6; 5.5 "Your turn" (`count_down(3)` prints 3, 2, 1, Go!).
- **Core:** Practice Q11: recursive `factorial` and a trace of `factorial(4)`. *Rubric (5): base case `n == 0` returns 1 (2), recursive case explained (1), calls down to `factorial(0)` (1), returns 1, 1, 2, 6, 24 (1).*
- **Stretch:** Practice Q13: sum of digits by recursion and by a loop, explaining `%` and `//`.

**Use.** Notes 5.5, Figures 5.6 and 5.7, recursion vs loop table · Exam: Q6, Q11, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.6 lambda

*30 min · second half of Session 6 · Medium*

::: keyidea
`lambda parameters: expression` makes a small nameless function. Its main use is as the `key` of `sorted()` or the function given to `map()` and `filter()`.
:::

**Open with.** "To sort students by marks, Python needs a tiny function: 'the marks of a student'. A full `def` feels heavy for one line." At `>>>`: `square = lambda x: x * x`, `add = lambda a, b: a + b`, `result = lambda marks: "Pass" if marks >= 40 else "Fail"` → `36 180 Pass Fail`.

**Board example.** Draw Figure 5.8: `map` changes every item, `filter` keeps some. Then the momo sales example: `sorted(sales, key=lambda d: d[1], reverse=True)` puts Thu 6100 first; `filter(lambda d: d[1] > 5000, sales)` gives Tue and Thu, still in day order, because `sorted()` did not change `sales`. Students change the target to 4500.

**Ask the class.**

1. "`list(map(lambda x: x * 10, [1, 2, 3]))`?" → **`[10, 20, 30]`**. A wrong answer means `map` is not yet "do this to every item".
2. "`list(filter(lambda m: m >= 40, [55, 32, 40]))`?" → **`[55, 40]`**. Leaving out 40 means they misread `>=`; `[True, False, True]` means they confuse `filter` with `map`.
3. "Why `key=len` and not `key=len()`?" → **without brackets, `len` is the function itself**, which `sorted()` calls for each item.

::: misconception
"A lambda is faster or more powerful than `def`." It is just a function without a name, and *more limited*: one expression, no loops, no `return`. Put the `def` vs `lambda` table on the board and keep lambda for tiny one-time functions.
:::

**Check before moving on.** "Rewrite `def double(x): return 2 * x` as a lambda." (`double = lambda x: 2 * x`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** 5.6 "Your turn": for `words = ["dal", "bhat", "tarkari", "achar"]`, the lengths with `map()` and the words longer than 4 letters with `filter()`. *Rubric: correct `map` with `list()` (2), correct `filter` lambda (2), both results right (2).*
- **Stretch:** Practice Q16 (c) and (d): sales above Rs 5000 with `filter()`, and sales from highest to lowest while `sales` keeps day order.

**Use.** Notes 5.6, Figure 5.8, `def` vs `lambda` table · Exam: Q3, Q16.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.7 Creating lists

*25 min · Session 7 · Easy*

::: keyidea
A list is an **ordered, mutable** collection in `[ ]`. Create it directly, with `list()`, with a loop and `append()`, or with a list comprehension.
:::

**Open with.** Ramesh records 30 days of sales. Thirty variables, `day1` to `day30`? Then no loop can go through them. A list is a numbered row of boxes on one labelled shelf.

**Board example.** Draw Figure 5.9: the name `sales` refers to one list object (this picture matters in 5.8). Run `list("momo")`, `list(range(1, 6))`, `morning + evening` and `[0] * 5`. Then the Jumla temperatures example: loop over Fahrenheit readings and `append()` each Celsius value, giving `[5.0, 4.0, 2.0, 0.0, 3.0, 6.0, 7.0]`; check 41 °F by hand. Show the comprehension `[n * n for n in range(1, 6)]` once.

**Ask the class.**

1. "What does `list("Nepal")` return?" → **`['N', 'e', 'p', 'a', 'l']`**. `['Nepal']` means they do not see a string as an iterable of characters.
2. "`[0] * 3` vs `[0, 3]`?" → **`[0, 0, 0]` (three zeros) vs a list of two elements**. Mixing them up means `*` on lists needs another example.
3. "Can `["Sita", 19, 3.8, True]` be a list?" → **yes**; any mix of types, even other lists.

::: misconception
"A list can hold only one type of value." Most lists hold one kind (all marks, all names), so it looks like a rule. Run `mixed = ["Sita", 19, 3.8, True]` and `nested = [["Sita", 78], ["Hari", 91]]` to show it is not.
:::

**Check before moving on.** "Write a list comprehension for the odd numbers from 1 to 9." (`[n for n in range(1, 10) if n % 2 == 1]` or `list(range(1, 10, 2))`)

**Assign.**

- **Easy:** the three 5.7 "Check yourself" questions.
- **Core:** 5.7 "Your turn": the multiplication table of 7 with a loop and `append()`, then as a list comprehension; give the last element (70). *Rubric: loop version (2), comprehension version (2), last element right (1).*
- **Stretch:** Practice Q14, the "creating" part only: show four ways to create a list, with output.

**Use.** Notes 5.7, Figure 5.9 · Exam: Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.8 Indexing and aliasing

*45 min · Session 7 and start of Session 8 · Hard*

::: keyidea
Elements are reached by index from 0 (or from −1 at the end) and can be changed in place. `b = a` makes an **alias** (a second name for the same list), not a copy.
:::

**Open with.** Write `["Sun", "Mon", "Tue", "Wed", "Thu"]` and two index rows under it: 0 to 4 and −5 to −1. Then `days[5]`: `IndexError`, the "one too far" mistake.

**Board example.** Students predict the `a`/`b`/`c` code: `b = a`, `b[0] = 99` changes `a`; `c = list(a)` does not. Draw Figure 5.10 (top) as name tags and arrows; check with `a is b` (`True`). Then `students.copy()` and `c2[0][1] = 99`: draw Figure 5.10 (bottom), shared inner lists. Last, `add_bonus` (changes the caller's list) vs `reset` (`marks = [0, 0, 0]` moves only the local tag).

**Ask the class.**

1. "`x = [1, 2, 3]`, `y = x`, `z = list(x)`, `y.append(4)`. What are `x` and `z`?" → **`[1, 2, 3, 4]` and `[1, 2, 3]`**. If `x` is unchanged, they think `y = x` copies.
2. "For `t = [7, 8, 9]`, what are `t[-1]` and `t[3]`?" → **9; `IndexError`**. Answering 9 for `t[3]` means they count from 1.
3. "In `add_bonus` and `reset`, which line changes an element, and which moves a name?" → **`marks[i] = marks[i] + 5` changes an element; `marks = [0, 0, 0]` moves the local name**. Same rule as scope.

::: misconception
"`b = a` makes a copy." Lists are bags, names are luggage tags: `b = a` puts a second tag on the same bag. `copy()` makes a new outer bag, but the small bags inside are shared. Draw the arrows every time and check with `is`.
:::

**Check before moving on.** "After `x = [1, 2]`, `y = x`, `y[0] = 5`, what is `x`?" (`[5, 2]`: `x` and `y` are one list)

**Assign.**

- **Easy:** 5.8 "Your turn" (bank queue: last person by negative index, third person, `queue[5]`).
- **Core:** Practice Q8: what is `students` after `c2[0][1] = 99`, and why; include a drawing like Figure 5.10. *Rubric: correct list (1), shallow copy explained (2), drawing shows shared inner lists (2).*
- **Stretch:** Practice Q16 (e): explain why `backup = sales` was "destroyed" by `sales.sort()`, and fix it.

**Use.** Notes 5.8, Figure 5.10, hottest-day worked example · Interactive: List indexing and slicing · Exam: Q8, Q14, Q16.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.9 Slicing

*25 min · Session 8 · Medium*

::: keyidea
`lst[start:stop:step]` makes a **new** list from `start` up to but **not including** `stop`. `lst[::-1]` reverses, `lst[:]` makes a shallow copy, and the original does not change.
:::

**Open with.** Ramesh wants the last seven days, or every second day. Indexing gives one element; a slice cuts out a part. Read `x[1:4]` aloud as "from 1, stop before 4", the same words as `range()` in Unit 4.

**Board example.** Draw Figure 5.11: `nums[1:4]` takes indices 1, 2, 3 → `[20, 30, 40]`. At `>>>`: `nums[::2]`, `nums[::-1]`, `nums[4:100]` → `[50, 60]` (no error). Step through `nums[4:1:-1]` → `[50, 40, 30]` on the interactive page. Then the 14-day sales example: `sales[:7]`, `sales[-3:]`, `sales[6::7]` (Saturdays: `[70, 75]`), `sales[7:][::-1]`.

**Ask the class.**

1. "`x = [5, 10, 15, 20, 25, 30]`. Give `x[2:5]` and `x[-2:]`." → **`[15, 20, 25]`, `[25, 30]`**. Including 30 in the first means they include `stop`.
2. "Why does `x[10]` raise an error but `x[10:]` does not?" → **a slice just stops at the end; it gives `[]`**. Students who expect an error treat slices like indices.
3. "Which slice gives the last 7 of 30 daily sales?" → **`sales[-7:]`**. `sales[23:30]` is also right; `sales[-7]` gives one element.

::: misconception
"`nums[1:4]` includes index 4." The 4 is written, so it feels included. Use the rule `stop - start` = number of elements (step 1): `nums[1:4]` has 3. Also `nums[:k] + nums[k:]` always gives the whole list back.
:::

**Check before moving on.** "`x = [5, 10, 15, 20, 25]`: give `x[1:3]` and `x[::-2]`." (`[10, 15]`; `[25, 15, 5]`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** 5.9 "Your turn": for `roll = [101, ..., 108]`, the last four, every second student from 102, and the list reversed, each with its result. *Rubric: each slice correct (1 each), each result correct (1 each).*
- **Stretch:** Predict `nums[-2:0:-2]` for `nums = [10, 20, 30, 40, 50, 60]` (start, direction, is index 0 taken?), then check on the interactive page.

**Use.** Notes 5.9, Figure 5.11, slice table · Interactive: List indexing and slicing · Exam: Q4, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.10 Built-in list functions

*25 min · Session 8 · Easy*

::: keyidea
`len`, `max`, `min`, `sum`, `sorted`, `list`, `any`, `all`, `enumerate` and `reversed` answer common questions about a list in one call. **None of them changes the list.**
:::

**Open with.** Month's end: how many days did we open? Best day, worst day, total? You could write a loop for each question, but Python has a ready-made tool for each: hand it the list, get an answer back.

**Board example.** Students type the class result example for `[14, 18, 7, 12, 20, 9, 16, 11]`: 8 students, highest 20, lowest 7, average 13.38, `any([m < 8 for m in marks])` → `True`, top three `sorted(marks, reverse=True)[:3]` → `[20, 18, 16]`, and `enumerate(marks, start=1)` finds "Student 3 needs help: 7". Then they run `sorted(marks)` on a line alone and print `marks`.

**Ask the class.**

1. "A student writes `sorted(marks)` on a line by itself. Why does nothing change?" → **`sorted()` returns a new list, which is thrown away**. Answering "it sorted it" is the misconception below.
2. "One expression for the average of `nums`. What if `nums` is empty?" → **`sum(nums) / len(nums)`; empty gives a division by zero error**. Students who say "0" have not linked `len` to the divisor.
3. "`any()` vs `all()`?" → **at least one true vs every one true**. Example: `any` = "did anyone fail?"; `all` = "did everyone get at least 35?"

::: misconception
"`sorted(marks)` sorts my list." The name suggests it. Rule from the table: every function here has "no" in "Changes the list?". Store or print the result, or use `marks.sort()` (5.11) to sort the list itself.
:::

**Check before moving on.** "Why is `enumerate()` better than a separate counter when you need position and value?" (it gives both as pairs; no counter to forget to add to)

**Assign.**

- **Easy:** 5.10 "Your turn" (`rain`): wettest amount, average to 2 places, every day with rain? Built-ins only.
- **Core:** Practice Q16 (a) and (b): functions returning the total and average of `sales`, and the best day's name and amount with `max()` and `index()`. *Rubric: (a) uses `sum()` and `len()` and returns (2), (b) `max()` and `index()` with a parallel list of day names (2).*
- **Stretch:** Practice Q12, the program part: print marks highest to lowest without changing the list.

**Use.** Notes 5.10, built-in functions table · Exam: Q12, Q16.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.11 List methods

*60 min · Session 9 · Medium*

::: keyidea
Methods are called with a dot. Most (`append`, `extend`, `insert`, `remove`, `pop`, `clear`, `sort`, `reverse`) change the list **in place**; `index`, `count` and `copy` leave it unchanged.
:::

**Open with.** Built-in functions *look at* a list; a shop's stock list must also *change*: items arrive, sell out, get sorted. `len(stock)` hands the list to a function; `stock.append("tea")` is a tool attached to the list.

**Board example.** Draw Figure 5.12: `append([3, 4])` gives length 3, `extend([3, 4])` gives length 4. Run `insert`, `remove` (first match only), `pop()` (returns the item), `index`, `count`; students check `len()` after each line. Then `result = marks.sort()` and `print(result)` → `None`; fill the `sort()` vs `sorted()` table from their answers. Show the mutable default trap: run `add_item` twice.

**Ask the class.**

1. ConcepTest 4: `b = a`, `c = a.copy()`, `b = b.sort()`, `print(a, b, c)`. → **`[1, 2, 3] None [3, 1, 2]`**. Option B (`b` is the sorted list) means they think `sort()` returns the list; option D means they think `copy()` makes an alias. Students test it before the re-vote.
2. "`lst = [1]`. Length after `lst.append([2, 3])`? After `extend([2, 3])` instead?" → **2; 3**.
3. "Which method removes an element *and* gives it back?" → **`pop()`**. `remove()` returns nothing.

::: misconception
"`marks = marks.sort()` stores the sorted list." A method that changes the list in place *does* a job and hands back nothing, like `print()`. Before assigning a method's result, read the "Changes the list?" column. Fix: `marks.sort()` alone, or `marks = sorted(marks)`.
:::

**In-class activity (10 min, pairs, exam practice).** Practice Q16 (e) or Q12; pairs check against the marking points in "Answers".

**Check before moving on.** "`m = [3, 1, 2]`, `m = m.sort()`, `print(m)`. Output and fix?" (`None`; `m.sort()` alone, or `m = sorted(m)`)

**Assign.**

- **Easy:** Practice Q5; 5.11 "Your turn" (`nums`).
- **Core:** Practice Q12. *Rubric (5): `sort()` in place, returns `None` (1); `sorted()` new list, any iterable (1); both take `reverse=` and `key=` (1); program with output (2).*
- **Stretch:** The teacher guide's "Class marks toolkit": `average`, recursive `rec_total`, top three with a `key=` lambda, and the `backup = students` bug fixed with `copy()`.

**Use.** Notes 5.11, Figure 5.12, method and sort-vs-sorted tables, classic list programs (homework reading) · Exam: Q5, Q12, Q14, Q16.
