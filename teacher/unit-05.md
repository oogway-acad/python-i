# Unit 5: Functions and Lists — Teacher Guide

## At a glance
**Hours:** 9 (nine 60-minute sessions). Sessions 1, 4, 5 and 7 can run in a classroom with a projector, for paper tracing and Peer Instruction. Sessions 2, 3, 6, 8 and 9 run in the computer lab: students learn functions and lists by calling them and checking what comes back.

**Learning objectives**
1. Define and call a function with `def`, `return` and a docstring, and say what it returns without `return`.
2. Explain reuse and decomposition, and split a problem into small functions.
3. Use positional, keyword and default arguments, `*args` and `**kwargs`.
4. Predict a variable's value using local and global scope, `global` and LEGB.
5. Write recursive functions with a correct base case, and trace the call stack.
6. Write `lambda` functions and use them with `sorted()`, `map()` and `filter()`.
7. Create, index, slice and change lists, and tell aliasing apart from copying.
8. Use the built-in list functions and list methods, and choose between `sort()` and `sorted()`.

**Hardest ideas**
- **`return` vs `print()`.** Students see the answer on the screen, so they believe it was returned (5.1 misconception).
- **Scope.** An assignment inside a function makes a new local variable. `global` is needed only to *assign* to a global name. `orders.append(...)` changes a global list without `global` (5.4, the note under "The global keyword").
- **The recursion call stack.** Students cannot see the waiting calls, so they do not expect work "on the way back up" (Figure 5.6).
- **Aliasing and copying.** `b = a` does not copy. `copy()` copies only the outer list (Figure 5.10).
- **`sort()` returns `None`.** `marks = marks.sort()` loses the list (5.11 misconception).

**Before Session 4: check the lab's Python version** with `python --version`. The notes use 3.12 messages. The `UnboundLocalError` wording in 5.4 is from 3.11 and later; older versions say "referenced before assignment". If the lab has 3.10 or older, tell the class before Session 4.

**Language tip:** keep these on the board all week. *Parameter = the box in the `def` line; argument = what you put in it.* *Return = hand the answer back.* *Scope = where a name can be used.* *Base case = the smallest job, done directly.* *Alias = a second name for the same list.* *In place = the list itself changes.*

## Session plan

### Session 1 (60 min): def, return vs print, None, docstrings (5.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" | Before you start |
| 5-10 | Hook: Ramesh's momo shop; Figure 5.1 | The big picture |
| 10-22 | Mini-lecture: parts of a function; `greet()` and `momo_bill()` live; Figure 5.2 step by step. Defining does not run the body | 5.1, Figure 5.2 |
| 22-30 | `bill_print` vs `bill_return`: students predict `y` before you run it | 5.1 return versus print |
| 30-38 | ConcepTest 1: vote, pair discussion, re-vote | |
| 38-50 | Worked example "A function for an electricity bill": students do step 6 (check 50 units by hand) before you show it | 5.1 |
| 50-55 | 5.1 "Check yourself" Q2 and Q3 in pairs | 5.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Docstrings, decomposition, several return values (5.1, 5.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q7 (`show(5)`) on paper | Q7 |
| 5-15 | Students type `momo_bill` with its docstring, then try `help(momo_bill)`. Then they do the 5.1 "Your turn" (`area_of_room`) | 5.1 Docstrings |
| 15-20 | Everyone changes `return` to `print` in `area_of_room` and runs `area_of_room(12, 10) + 5`. They read the last line of the `TypeError` | 5.1 None |
| 20-38 | Worked example "A marksheet built from small functions": type it, run it, then change 60 to 65 (5.2 "Check yourself" Q3); Figure 5.3 | 5.2, Figure 5.3 |
| 38-45 | "Returning several values": `a, b = f()` at `>>>` | 5.2 |
| 45-55 | 5.2 "Your turn" (`grace(marks)`), then call it from `report()` | 5.2 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Parameters and arguments (5.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.2 "Check yourself" Q1 and Q2 | 5.2 |
| 5-15 | Mini-lecture: argument vs parameter ("boxes"); positional, keyword, default; Figure 5.4 | 5.3, Figure 5.4 |
| 15-30 | Worked example "A tea shop order with default and keyword arguments": students type it and add 3 calls of their own, saying each result to a neighbour before pressing Enter | 5.3 |
| 30-38 | Error hunt: students type `intro(name="Gita", "Dharan")` and `def f(a=1, b):` and read both errors | 5.3 misconception, Check yourself Q2 |
| 38-50 | `*args` (`total()`) and `**kwargs`. Show that `prices` is a tuple; do not teach tuples yet (Unit 6) | 5.3 |
| 50-55 | 5.3 "Your turn" (`simple_interest`) | 5.3 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Local and global scope, LEGB (5.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.3 "Check yourself" Q1 | 5.3 |
| 5-15 | Mini-lecture: whiteboard vs notice-board picture; `make_tea()` and the `NameError`; reading the global `VAT` | 5.4 |
| 15-27 | Worked example "Tracing scope step by step": draw two boxes, "global" and "inside `interest()`"; students put each variable in the right box before you reveal it on the interactive page "Function calls and scope" | 5.4 |
| 27-35 | `global visitors`, then the same code without it and the `UnboundLocalError`. Then the in-place note: `orders.append("momo")` needs no `global` | 5.4 The global keyword |
| 35-45 | ConcepTest 2: vote, pair discussion, re-vote | |
| 45-52 | LEGB: Figure 5.5 and the `outer()`/`inner()` example. Then 5.4 "Check yourself" Q3 (a global named `len`) | 5.4, Figure 5.5 |
| 52-55 | 5.4 "Your turn" (`add_bonus`) | 5.4 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min): Recursion and the call stack (5.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.4 "Check yourself" Q1 and Q2 | 5.4 |
| 5-17 | Mini-lecture: two mirrors; base case, recursive case; `factorial`; $n! = n \times (n-1)!$ on the board | 5.5 |
| 17-34 | In-class activity: "Human call stack" (see below); then match each arrow in Figure 5.6 to a volunteer's action | 5.5, Figure 5.6 |
| 34-44 | ConcepTest 3: vote, pair discussion, re-vote | |
| 44-55 | Pairs trace `sum_digits(5728)` as a chain of calls and returns, like Figure 5.6. Then Figure 5.7 (`fib(2)` is calculated twice) | 5.5 Sum of digits, Figure 5.7 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): RecursionError, power, lambda (5.5, 5.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.5 "Check yourself" Q3 (`factorial(3)` chain) | 5.5 |
| 5-15 | Students run the tracing version of `factorial` below. The indentation shows the stack grow and shrink | 5.5 The call stack |
| 15-22 | Everyone runs `forever(1)` and reads the last line; then `sys.getrecursionlimit()` | 5.5 RecursionError |
| 22-32 | Worked example "Recursive power function". Then the 5.5 "Your turn" (`count_down`) | 5.5 |
| 32-40 | lambda at `>>>`: `square`, `add`, `result`. "A function with no name, one expression" | 5.6 |
| 40-52 | Worked example "Sorting a momo shop's daily sales"; Figure 5.8. Students then change the target to 4500 | 5.6, Figure 5.8 |
| 52-55 | 5.6 "Your turn" (`words`) | 5.6 |
| 55-60 | Exit ticket, Session 6 | |

Tracing version of `factorial` for 5-15 (checked on Python 3.12):
```python
def factorial(n):
    print("  " * (4 - n) + "start factorial(" + str(n) + ")")
    if n == 0:
        result = 1
    else:
        result = n * factorial(n - 1)
    print("  " * (4 - n) + "factorial(" + str(n) + ") returns " + str(result))
    return result

print(factorial(4))
```
It prints five `start` lines, each indented one step deeper, then the five `returns` lines (1, 1, 2, 6, 24) moving back out, and finally `24`.

### Session 7 (60 min): Creating lists, indexing, aliasing (5.7, 5.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.6 "Check yourself" Q1 and Q2 | 5.6 |
| 5-15 | Mini-lecture: list, element, Figure 5.9; ways to create; `list("Nepal")`; `+` and `*` | 5.7, Figure 5.9 |
| 15-22 | Worked example "A list of daily temperatures"; then the list comprehension version, shown once | 5.7 |
| 22-32 | Positive and negative indices: draw the two index rows under `["Sun", ... "Sat"]`. Then `IndexError` and changing an element | 5.8 |
| 32-47 | Aliasing: predict the `a`/`b`/`c` code, then draw Figure 5.10 (top) as name tags and arrows. Then predict the `students`/`c2` code and draw Figure 5.10 (bottom). Pairs answer Practice Q8 | 5.8 Aliasing, Figure 5.10, Q8 |
| 47-55 | "Lists passed to functions": `add_bonus` vs `reset`. Ask: "which line changes an element, and which line moves a name?" | 5.8 |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min, lab): Slicing and built-in functions (5.9, 5.10)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.8 "Check yourself" Q3 | 5.8 |
| 5-12 | Worked example "Finding the hottest day by index": students type and run it | 5.8 |
| 12-25 | Slicing at `>>>`: Figure 5.11, then step, `[::-1]`, `x[10:]` vs `x[10]`; step through `nums[4:1:-1]` on the interactive page "List indexing and slicing" | 5.9, Figure 5.11 |
| 25-35 | Worked example "Weekly reports from 14 days of sales"; then the 5.9 "Your turn" (`roll`) | 5.9 |
| 35-50 | Worked example "Class result analysis": students change the marks and run it again. Then they run `sorted(marks)` alone and print `marks` | 5.10 |
| 50-55 | 5.10 "Your turn" (`rain`) | 5.10 |
| 55-60 | Exit ticket, Session 8 | |

### Session 9 (60 min, lab): List methods, sort() vs sorted(); unit review (5.11)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q4 | Q4 |
| 5-15 | `append` vs `extend` (Figure 5.12), `insert`, `remove`, `pop`, `index`, `count`. Students check `len()` after each line | 5.11, Figure 5.12 |
| 15-23 | `sort()`: students type `result = marks.sort()` and `print(result)`. Fill the sort-vs-sorted table on the board from their answers | 5.11 sort() versus sorted() |
| 23-30 | ConcepTest 4: vote, pair discussion, then each student *tests it* before the re-vote | |
| 30-40 | Worked example "Managing a kirana shop's stock list"; then the 5.11 "Your turn" (`nums`) | 5.11 |
| 40-45 | The mutable default trap: run `add_item` twice | 5.11 |
| 45-55 | Exam practice in pairs: Practice Q16 (e) or Q12; check against the marking points in "Answers" | Q12, Q16, Answers |
| 55-60 | Exit ticket, Session 9; set the assignment | |

Keep each lecture segment to 15 minutes or less, followed by a vote, a paper trace or typing. If a lab runs late, set the "Your turn" box as homework; do not cut the typing. Set 5.11 "Classic list programs" (linear search, bubble sort) as homework reading: they are exam favourites.

## ConcepTests
All outputs were checked on Python 3.12.

**ConcepTest 1 (Session 1).** What happens?
```python
def double(n):
    print(n * 2)

x = double(4)
print(x + 1)
```
A. `8` then `9`  B. `9` only  C. `8`, then a `TypeError`  D. a `TypeError` only; nothing is printed
**Answer: C.** A: thinks `print()` gives the value back (5.1 misconception). B: thinks the function's printing is "saved" for later and not shown. D: thinks the error is found before any line runs. In fact `double(4)` runs and prints `8` first. `x` is `None`, so `None + 1` fails (5.1, "None: the default return value").

**ConcepTest 2 (Session 4).** What does this print?
```python
orders = ["momo"]

def add(item):
    orders.append(item)

def reset():
    orders = []

add("tea")
reset()
print(orders)
```
A. `['momo', 'tea']`  B. `[]`  C. an error: `add()` needs `global orders`  D. `['momo']`
**Answer: A.** B: believes an assignment inside a function changes the global (5.4 misconception). In fact `orders = []` makes a new local list. C: believes *any* change to a global needs `global`. It is needed only to assign to the name. D: believes `append` inside a function changes only a local copy.

**ConcepTest 3 (Session 5).** What does `show(3)` print?
```python
def show(n):
    if n == 0:
        return
    print(n, end=" ")
    show(n - 1)
    print(n, end=" ")

show(3)
```
A. `3 2 1`  B. `3 2 1 1 2 3`  C. `3 2 1 0 0 1 2 3`  D. `3 3 2 2 1 1`
**Answer: B.** A: thinks a call ends when it calls itself, so the line after the call never runs. This is the call-stack misconception: each call *waits*, then finishes (Figure 5.6). C: forgets that the base case returns before any `print`. D: thinks each call does both prints before the next call starts.

**ConcepTest 4 (Session 9).** What does this print?
```python
a = [3, 1, 2]
b = a
c = a.copy()
b = b.sort()
print(a, b, c)
```
A. `[3, 1, 2] [1, 2, 3] [3, 1, 2]`  B. `[1, 2, 3] [1, 2, 3] [3, 1, 2]`  C. `[1, 2, 3] None [3, 1, 2]`  D. `[1, 2, 3] None [1, 2, 3]`
**Answer: C.** A: thinks `b = a` copies (5.8 misconception) *and* that `sort()` returns the list. B: knows aliasing but thinks `sort()` returns the sorted list (5.11 misconception). D: thinks `copy()` makes an alias too. `b.sort()` sorts the one list that `a` also names; then `b` is moved to `None`.

## In-class activity
**"Human call stack"** (13 min, Session 5, whole class)
1. Five volunteers stand in a line, holding A4 cards `factorial(4)` to `factorial(0)`. Each card has two blanks: *"I am waiting for: ____"* and *"I return: ____"*.
2. `factorial(4)` says "4 times factorial(3)", fills the first blank and taps the next student. Volunteers **stay standing** while they wait.
3. `factorial(0)` calls no one: it writes `1`, says it aloud and sits down.
4. Each student then multiplies by the number received, writes and says the return value, and sits. Only the last student standing (the top of the stack) may sit.
5. The rest of the class writes the order of calls and the order of returns.

**Expected output:** calls in the order 4, 3, 2, 1, 0; returns in the order 0, 1, 2, 3, 4, with values 1, 1, 2, 6, 24. At the deepest point, 5 students are standing. That is the "five waiting calls" in Figure 5.6. Ask: "What if `factorial(0)` also called someone?" (No one sits down: `RecursionError`.) This prepares students for Practice Q11.

## Exit ticket
**Session 1**
1. With `bill_print` from 5.1, what does `print(bill_print(2, 180))` show? *(`360`, then `None`)*
2. Why can the caller add VAT to `bill_return(2, 180)` but not to `bill_print(2, 180)`?

**Session 2**
1. `def f(): return 5, 10` and `a, b = f()`. What is `b`? *(10)*
2. Give one reason to write a function for code that is used only once.

**Session 3**
1. `def area(l, b=1): return l * b`. What are `area(b=3, l=4)` and `area(5)`? *(12 and 5)*
2. Why is `def f(a=1, b):` an error?

**Session 4**
1. `n = 10`, then `def g(): n = 99`, then `g()` and `print(n)`. Output? *(10)*
2. Does `def add(x): orders.append(x)` need `global orders`? Why? *(No; the name is not assigned)*

**Session 5**
1. Write the calls and returns for `sum_digits(472)`. *(2 + sum_digits(47) → 7 + sum_digits(4) → 4; total 13)*
2. What are the base case and the recursive case in `factorial`?

**Session 6**
1. `list(map(lambda x: x * 10, [1, 2, 3]))`? *(`[10, 20, 30]`)*
2. `list(filter(lambda m: m >= 40, [55, 32, 40]))`? *(`[55, 40]`)*

**Session 7**
1. `x = [1, 2, 3]`, `y = x`, `z = list(x)`, `y.append(4)`. What are `x` and `z`? *(`[1, 2, 3, 4]` and `[1, 2, 3]`)*
2. For `t = [7, 8, 9]`, what are `t[-1]` and `t[3]`? *(9; IndexError)*

**Session 8**
1. `x = [5, 10, 15, 20, 25, 30]`. Give `x[2:5]` and `x[-2:]`. *(`[15, 20, 25]`, `[25, 30]`)*
2. A student writes `sorted(marks)` on a line by itself. Why does nothing change?

**Session 9**
1. `m = [3, 1, 2]`, `m = m.sort()`, `print(m)`. Output, and the fix? *(`None`; write `m.sort()` alone, or `m = sorted(m)`)*
2. `lst = [1]`. What is the length after `lst.append([2, 3])`? After `lst.extend([2, 3])` instead? *(2; 3)*

## Common sticking points
- **`return` vs `print()`.** `print()` is the shopkeeper *saying* the price aloud; `return` is *handing you a written slip*. You can add VAT only to a number on a slip. In the lab, always ask "what does the caller get?" and let students check with `x = f(...)` and `print(x)`. This also explains a stray `None` in `print(f())`.
- **`global` only for assignment.** Separate the *name tag* from the *box*. `global` answers one question: "may this function move the tag `visitors`?" `orders.append()` does not move the tag; it puts something in the box, so no `global`. Point to the last row of the local/global table in 5.4, and prefer parameters and `return` to `global`.
- **`UnboundLocalError`.** Students expect the global value to be read first and then the local one created. Explain that Python decides "local or not" for the **whole** function before it runs any line, so one assignment anywhere makes the name local everywhere in it.
- **The call stack.** Use a pile of plates: each call adds a plate on top, and only the top plate can come off. Work written after the recursive call happens as plates come off (ConcepTest 3, the Session 6 trace). If the lab has internet, pythontutor.com draws each call as a frame.
- **Base case.** Two checks for every recursive function: "Is there an `if` that returns without calling?" and "Does every call get closer to it?" (5.5 misconception).
- **Aliasing vs shallow copy (Figure 5.10).** Lists are bags; names are luggage tags. `b = a` puts a second tag on the same bag. `copy()` makes a new outer bag, but the small bags inside (inner lists) are not copied: both outer bags hold the *same* small bags. Draw the arrows every time and check with `is`. Mention `copy.deepcopy()` only if asked.
- **A list passed to a function.** The parameter is another tag on the caller's bag (`add_bonus`); `marks = [0, 0, 0]` moves only the local tag (`reset`). Same rule as scope.
- **`sort()` returning `None`.** Rule: a method that changes the list in place (`sort`, `reverse`, `append`, …) *does* a job and hands back nothing, like `print()`. Before assigning a method's result, students read the "Changes the list?" column of the 5.11 summary table. The opposite mistake is `sorted(marks)` with the result thrown away (5.10 misconception).
- **Slice `stop`.** Read `x[1:4]` aloud as "from 1, stop before 4", the same words as `range()` in Unit 4.

## Assignment idea
**"Class marks toolkit"** (take-home or lab, 1 week)
Write `toolkit.py` for `students = [["Sita", 78], ["Hari", 91], ["Gita", 65], ["Ram", 84]]` (students may use their own group's names and marks).
1. `average(marks)` **returns** the average rounded to 2 places; `rec_total(marks)` returns the sum of a list **by recursion** (base case: the empty list; recursive case: `marks[0] + rec_total(marks[1:])`).
2. Print the top three students with `sorted()`, a `key=` lambda and a slice, and show that `students` keeps its order.
3. Show the bug `backup = students` followed by `students.sort(...)`. Then fix it with `copy()`, and print `backup is students` before and after the fix.
4. Write 80-120 words that explain, with one drawing like Figure 5.10, why the first backup "changed".

Reference output for the sample data: average `79.5`; `rec_total` gives `318`, the same as `sum()`; the top three are Hari 91, Ram 84 and Sita 78.

**Rubric (10 marks):** functions return (not print) correct values and have docstrings (2); recursive function has a correct base case and matches `sum()` (2); top three correct, original order kept (2); alias bug shown and fixed with correct `is` output (2); explanation and drawing correct (2).
