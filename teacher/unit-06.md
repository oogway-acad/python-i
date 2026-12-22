# Unit 6: Tuples, Sets and Dictionaries — Teacher Guide

## At a glance
**Hours:** 9 (nine 60-minute sessions). Sessions 1, 3, 5 and 7 can run in a classroom with a projector. Sessions 2, 4, 6, 8 and 9 run in the computer lab, one student per machine if possible. The classroom sessions introduce each new type and use votes. The lab sessions let students run the same code and see the errors for themselves. Do not move the lab sessions to the classroom. Students learn `KeyError`, `TypeError: unhashable type` and the `fromkeys` trap best when they see the error or the wrong output on their own screen.

**Learning objectives**
1. Create tuples (empty, one-element, without brackets), pack and unpack them, and explain immutability.
2. Use `tuple()`, `len`, `max`, `min`, `sum`, `sorted`, `count`, `index`, indexing and slicing on tuples.
3. Sort a list of tuples with a `lambda` key and traverse it with unpacking and `enumerate`.
4. Join collections with `zip()` and separate them with `zip(*...)`, including unequal lengths.
5. Create sets and use their methods and the union, intersection, difference, symmetric difference and subset operations.
6. Create, access, change, compare and traverse dictionaries and nested dictionaries.
7. Choose between list, tuple, set and dict for a task, and justify the choice.
8. Write short record-keeping programs with these collections.

**Hardest ideas**
- **What makes a tuple, and what "cannot change" means.** The comma makes a tuple, not the brackets, so `(5)` is an integer. A tuple that holds a list can still change inside, so it is not hashable (6.1).
- **`zip(*pairs)`.** The star in a function call is new, and students cannot picture where the elements go (6.5).
- **Dictionary values that are missing or shared.** `d[k]` vs `get()`, the `fromkeys` shared list, and finding the right level in a nested dictionary (6.7).

**Before Session 1: check the lab.** Run `python --version` on one lab machine. The notes need Python 3.10 or newer for `zip(..., strict=True)` (6.5) and 3.7 or newer for dictionary order. The error messages in the notes come from 3.12, and older versions give shorter messages. Also try the set-order demo for Session 5 in a terminal: `python -c "print({'momo', 'tea', 'samosa', 'lassi'})"`, run four or five times. On 3.12 the order changed on almost every run. Use `python3` on Linux.

**Marking note.** When an answer is a set, accept the elements in any order. For a set of strings, the order Python prints changes from run to run. When you write an expected answer on the board, use `sorted(...)`, as the notes do.

**Language tip:** write these plain meanings on the board and keep them up for the whole unit. *Immutable = locked; cannot be changed.* *Hashable = has a fixed ID number, so it can be a key.* *Key = the name you look up.* *Iterable = something you can loop over.* *Traverse = visit each element once.*

## Session plan

### Session 1 (60 min): Creating tuples, packing, immutability, hashability (6.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions in "Before you start" (slice, `continue`, `key=len`) | Before you start |
| 5-10 | Hook: the college office story (fixed date, no repeats, find by roll number); Figure 6.1 | The big picture, Figure 6.1 |
| 10-20 | Mini-lecture: tuple, element; run the "Ways to create a tuple" code live; stress `days` ("commas make it"); the one-element trap at `>>>` | 6.1 |
| 20-28 | ConcepTest 1: vote, pair discussion, re-vote | 6.1 misconception |
| 28-38 | Packing and unpacking, Figure 6.2; the swap line; `a, b = (1, 2, 3)` and its `ValueError`; `first, *rest` | 6.1, Figure 6.2 |
| 38-45 | Immutability: `location[0] = 28.0` and `.append`; then "A tuple that contains a list" and `hash()` live | 6.1 |
| 45-52 | ConcepTest 2: vote, pair discussion, re-vote | 6.1 hashable |
| 52-55 | Think-pair-share: 6.1 "Check yourself" Q1 (which are tuples?) | 6.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): tuple(), built-in functions, indexing and slicing (6.2, 6.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.1 "Check yourself" Q2 and Q3 | 6.1 |
| 5-12 | Students type the "Bus stop record" example, then change step 4 to `stop[3] = 1400` and read the error. Fast students do the 6.1 "Your turn" | 6.1 Bus stop |
| 12-22 | At `>>>`: `tuple()` from a list, string, range and `5`; the `temps` built-ins. Point out that `sorted()` returns a **list** | 6.2 |
| 22-30 | Worked example "Weekly temperature report": students predict each line before running; then 6.2 "Your turn" | 6.2 |
| 30-40 | `months` indexing and slicing, Figure 6.3: before each Enter, students tell their neighbour the answer | 6.3, Figure 6.3 |
| 40-50 | Worked example "Seasons from the month tuple", then 6.3 "Your turn" (fees) | 6.3 |
| 50-55 | 6.3 "Check yourself" Q2 and Q3 (`t[4]` vs `t[4:5]`; why `t[10:20]` is safe) | 6.3 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): Comparing, sorting and traversing tuples (6.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.2 "Check yourself" Q3 | 6.2 |
| 5-15 | "How Python compares two tuples": show each of the four `>>>` lines; the class votes True/False with hands before you reveal it | 6.4 |
| 15-27 | Mini-lecture: key function, Figure 6.4; the `by_marks` output and the Sita/Anil tie (stable sort); the `(-r[1], r[0])` key | 6.4, Figure 6.4 |
| 27-35 | Traversing: way 1 vs way 2 side by side; `for rank, (name, marks) in enumerate(...)` | 6.4 |
| 35-47 | Worked example "Canteen best-seller report": pairs write the ranking on paper before you reveal it; then 6.4 "Your turn" (rank by income) | 6.4 |
| 47-55 | Pairs: 6.4 "Check yourself" Q1 and Q3 | 6.4 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): zip() and zip(*) (6.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.4 "Check yourself" Q2 (sort by GPA) | 6.4 |
| 5-15 | Students type the "Using zip()" code; then the unequal-lengths line and `strict=True` | 6.5, Figure 6.5 |
| 15-20 | `list(z)` twice: "a zip object is used up" | 6.5 |
| 20-30 | Star in a call: `print(nums)` vs `print(*nums)`; then rewrite `zip(*pairs)` on the board (see sticking points) | 6.5 inverse zip |
| 30-37 | ConcepTest 3: vote, then each student **tests it** before the re-vote | 6.5 |
| 37-50 | Worked example "Marksheet from three lists": type and run, then add a fifth student to all three lists. Fast students do 6.5 "Your turn" | 6.5 |
| 50-55 | 6.5 "Check yourself" Q1 and Q3 | 6.5 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min): Sets, the set class, set operations (6.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.5 "Check yourself" Q2 (what does the `*` do?) | 6.5 |
| 5-15 | Hook: the coding-club form signed twice. Run "Creating a set"; `{}` vs `set()`; the set-order demo on the projector (see sticking points) | 6.6 |
| 15-23 | Hashable values: `{(0, 0), (1, 2)}` works, `{[1, 2]}` fails. Link it to Session 1. `s[0]` and "subscriptable" | 6.6 |
| 23-33 | Methods table; `remove` vs `discard`; `pop()` gives "some" element | 6.6 set class |
| 33-48 | Set operations: definitions, Figure 6.6 drawn as three regions (or the interactive page "Set operations"); run the `A`, `B` code; `A | [2, 3]` fails but `A.union([2, 3])` works | 6.6, Figure 6.6 |
| 48-55 | Think-pair-share: 6.6 "Check yourself" Q1 and Q2 | 6.6 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): Set practice, subsets, frozenset (6.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q7 (`s = {}`, `len({1, 2, 2, 3})`) | Q7 |
| 5-15 | Students type the methods code (`add`, `update`, `discard`, `remove`, `pop`), then `s.remove(9)` | 6.6 set class |
| 15-30 | Worked example "Coding club and football club": run it, then add roll 3 to `football` and predict which lines change | 6.6 |
| 30-38 | At `>>>`: subset, superset, `<`, `isdisjoint`; `frozenset` and `fs.add(4)` | 6.6 |
| 38-48 | 6.6 "Your turn" (BCA/BIT). Students also `print(bca | bit)` without `sorted`, run the script twice, and compare with a neighbour | 6.6 |
| 48-55 | Exam practice: plan Practice Q8 in pairs and check it against the marking points | Q8, Answers |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min): Dictionaries: creating, accessing, updating, comparing (6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.6 "Check yourself" Q3 | 6.6 |
| 5-10 | Hook: the 30-item momo menu; Figure 6.7 | 6.7, Figure 6.7 |
| 10-20 | The six ways to create a dict; key rules; `seats` with tuple keys and `{["Sita"]: 78}` failing (hashability again) | 6.7 Creating |
| 20-30 | `[ ]` vs `get()` live: `menu["pizza"]`, `get("pizza")`, `get("pizza", 0)`, `30 in menu` | 6.7 Accessing |
| 30-37 | ConcepTest 4: vote, pair discussion, re-vote | 6.7 |
| 37-43 | Add, update, delete: one syntax `d[k] = v` for both adding and updating | 6.7 |
| 43-55 | Comparing: `shop_a == shop_b`; key views; worked example "Comparing two price lists": pairs predict the output before you run it | 6.7 Comparing |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min, lab): Dict methods, counting, grouping, traversing (6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.7 "Check yourself" Q1 | 6.7 |
| 5-17 | Students type the methods code and label each output line with the method from the table | 6.7 Methods |
| 17-25 | Counting votes: type it and trace the first three votes; then count the letters of their own name | 6.7 Counting |
| 25-35 | Grouping with `setdefault`; then the `fromkeys` misconception box: run it and add `print(groups["BCA"] is groups["BIT"])` | 6.7 Counting, misconception 1 |
| 35-47 | Traversing: keys, `values()`, `items()`, sort by value; then the `stock` `RuntimeError` and the `list(stock)` fix | 6.7 Traversing |
| 47-55 | 6.7 "Check yourself" Q2 (`popitem`): predict, then run | 6.7 |
| 55-60 | Exit ticket, Session 8 | |

### Session 9 (60 min, lab): Nested dictionaries, choosing a collection, review (6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q4 (tuple key vs list key) | Q4 |
| 5-15 | Figure 6.8; students type `students` and reach three values by chaining keys; the shallow-copy demo | 6.7 Nested, Figure 6.8 |
| 15-28 | Worked example "Student report from nested records": type, run, step through one student on the interactive page "Walking through a nested dictionary", add the type-label lines (see sticking points), then change `>` to `>=` | 6.7 Traversing nested |
| 28-36 | 6.7 "Your turn" (subject averages) | 6.7 |
| 36-50 | In-class activity: "Which collection?" (see below) | 6.7 Choosing, Figure 6.9 |
| 50-55 | Exam preview: Q13 and Q15; show their marking points in "Answers" | Q13, Q15 |
| 55-60 | Exit ticket, Session 9; set the assignment | |

Keep each lecture segment to 15 minutes or less, and follow it with a vote, a prediction on paper or typing at the machine. If a lab session runs late, set the "Your turn" box as homework. Do not cut the typing.

## ConcepTests

**ConcepTest 1.** What does this print?
```python
x = (5)
y = (5,)
print(x * 2, y * 2)
```
A. `10 10`  B. `(5, 5) (5, 5)`  C. `10 (5, 5)`  D. `(10,) (5, 5)`
**Answer: C.** (Checked on Python 3.12.) A: thinks the comma changes nothing. B: thinks brackets make a tuple, so `x` is a tuple too (6.1 misconception). D: thinks `*` multiplies each element of a tuple, as in maths. For tuples, `*` repeats.

**ConcepTest 2.** `t = ([70, 85], "Sita")`. Which line runs **without** an error?
A. `t[0] = [90]`  B. `t[0].append(90)`  C. `t.append(90)`  D. `marks = {t: "first term"}`
**Answer: B.** A: thinks a tuple can change if you replace a whole element (`TypeError: 'tuple' object does not support item assignment`). C: carries list methods over to tuples (`AttributeError`). D: thinks "tuple, so hashable". A tuple that contains a list has no hash (`TypeError: unhashable type: 'list'`). After the re-vote, show that `t` is now `([70, 85, 90], 'Sita')`. The tuple holds the same list as before, and only the list's contents changed.

**ConcepTest 3.** What does this print?
```python
pairs = [("a", 1), ("b", 2), ("c", 3)]
letters, nums = zip(*pairs)
print(nums)
```
A. `(1, 2, 3)`  B. `[1, 2, 3]`  C. `('b', 2)`  D. `ValueError: too many values to unpack`
**Answer: A.** B: thinks unzipping gives lists. The results are tuples (6.5). C: ignores the star and thinks `nums` gets the second pair. D: thinks `zip(*pairs)` still gives three pairs. That would be true **without** the star: `letters, nums = zip(pairs)` does raise `ValueError: too many values to unpack (expected 2)`. Let students who chose D try that line.

**ConcepTest 4.** What happens?
```python
count = {}
for v in ["tea", "momo", "tea"]:
    count[v] = count[v] + 1
print(count)
```
A. `{'tea': 2, 'momo': 1}`  B. `KeyError: 'tea'`  C. `{'tea': 1, 'momo': 1}`  D. `{}`
**Answer: B.** On the first vote, `count["tea"]` is read before anything is stored. A: expects a missing key to count as 0. That is what `get(v, 0)` does, and it is the fix (6.7 "Counting with a dictionary"). C: thinks the assignment creates each key and ignores the repeat. D: thinks the loop skips silently when a key is missing.

## In-class activity
**"Which collection?": choose, create, justify** (14 min, Session 9, pairs at one machine)
Show 6 cards on the projector. For each card, the pair writes (1) the collection type, (2) one line that creates it with sample data, run at `>>>`, and (3) one reason, using a word from Figure 6.9.
1. The 7 days of the week.
2. Roll numbers scanned at the library door today. Some students scan twice.
3. District code to district name (KTM to Kathmandu).
4. A customer's online cart. Items are added and removed.
5. An exam hall plan: which student sits at row 1, seat A?
6. Students who have paid fees **and** are on the exam list.

**Expected output:**
```python
days = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")   # 1 tuple: fixed, ordered
present = set([12, 7, 12, 30, 7])                           # 2 set: repeats removed; len is 3
districts = {"KTM": "Kathmandu", "PKR": "Pokhara"}          # 3 dict: look up by code
cart = ["momo", "tea"]                                      # 4 list: changes, keeps order
seats = {(1, "A"): "Sita", (1, "B"): "Hari"}                # 5 dict with tuple keys
fee_paid = {101, 102, 104}
exam_list = {101, 103, 104}
print(sorted(fee_paid & exam_list))                         # 6 set intersection: [101, 104]
```
Call 2-3 pairs to the board. Then ask the follow-up for card 5: "Could the key be the list `[1, "A"]`?" Let them try it. It gives `TypeError: unhashable type: 'list'`, which brings together hashability from 6.1, 6.6 and 6.7. The usual wrong answer is a list for card 2. Ask "how many students came?" and let them see that `len` counts 12 twice. This prepares students for Practice Q12 and Q15.

## Exit ticket
**Session 1**
1. What is the type of `("Pokhara")`, and of `("Pokhara",)`? *(`str`; `tuple`)*
2. Why can `([1], 2)` not be a dictionary key?

**Session 2**
1. `t = (4, 1, 4, 9)`. Write `t[1:3]`, `sorted(t)` and the type of `sorted(t)`. *(`(1, 4)`, `[1, 4, 4, 9]`, list)*
2. Why does `t.sort()` fail?

**Session 3**
1. Is `(2, 9) < (3, 0)` True or False? Why? *(True; 2 < 3 decides)*
2. Sort `[("Om", 19), ("Uma", 22), ("Bal", 20)]` by age, oldest first. *(`sorted(..., key=lambda r: r[1], reverse=True)`)*

**Session 4**
1. What is `list(zip("ab", [1, 2, 3]))`? *(`[('a', 1), ('b', 2)]`)*
2. Write one line that splits `menu = [("tea", 30), ("momo", 150)]` into `names` and `prices`. *(`names, prices = zip(*menu)`)*

**Session 5**
1. How do you make an empty set, and what does `{}` make? *(`set()`; an empty dict)*
2. Your screen shows `{'tea', 'momo'}` and your friend's shows `{'momo', 'tea'}` for the same code. Who is wrong? *(neither: a set has no order)*

**Session 6**
1. `A = {1, 2, 3}`, `B = {3, 4}`. Write `A - B` and `A ^ B`. *(`{1, 2}`; `{1, 2, 4}`)*
2. When would you choose `discard()` instead of `remove()`?

**Session 7**
1. `"pizza"` is not in `menu`. What do `menu["pizza"]` and `menu.get("pizza", 0)` each do?
2. Is `{"a": 1, "b": 2} == {"b": 2, "a": 1}`? *(True: order does not matter)*

**Session 8**
1. Complete the counting line: `count[v] = ______ + 1`. *(`count.get(v, 0)`)*
2. What does this print? `d = dict.fromkeys(["x", "y"], []); d["x"].append(1); print(d)` *(`{'x': [1], 'y': [1]}`)*

**Session 9**
1. Write the expression for Hari's Python mark in the student report example. *(`students[102]["marks"]["Python"]`, 91)*
2. Which collection would you use for each student's phone number, looked up by roll number? Why?

## Common sticking points
- **The `(5,)` trap.** Do not say "tuples use round brackets". Say "**commas** make tuples; brackets only group, as in maths". Write `(2 + 3) * 4` next to `(5)` on the board: no one thinks the first bracket makes a tuple. Then ask the class to point at the comma in every tuple you write. If there is no comma, there is no tuple. A string is the trap students hit most often: `city = ("Kathmandu")` and then `len(city)` gives 9, not 1.
- **A tuple that contains a list.** Use a row of lockers with fixed labels. A tuple is a row of locked lockers: you cannot take out what is in a locker or put something else in. But if one locker holds a **bag** (a list), you can still put things into the bag. `t[0].append(90)` adds to the bag. `t[0] = [1]` tries to swap the bag, and the lock stops it. For hashability, use a library call number. The number is stamped on the book once. If the book's pages could change, the number could be wrong, and the librarian could never find the book again. So Python refuses to stamp anything with a bag inside. The `hash()` lines in 6.1 make this concrete.
- **`zip(*pairs)`.** Teach it in two steps. Never show it in one. Step 1 is `print(*nums)`: the star "opens the box", so three numbers go in instead of one list. Step 2: on the board, rewrite `zip(*[("Sita", 78), ("Hari", 91), ("Gita", 65)])` as `zip(("Sita", 78), ("Hari", 91), ("Gita", 65))`. Then circle the first elements in one colour and the second elements in another. A physical version works well too. Three students each hold a name card in the left hand and a mark card in the right hand. "Zip star" means everyone puts the left card in pile 1 and the right card in pile 2. Zipping is the same thing backwards.
- **Set print order is not fixed.** Students who see `{1, 2, 3}` from `{3, 1, 2}` decide that sets sort themselves. Show `{100, 5, 9}`: it printed `{9, 100, 5}` on Python 3.12. Then, in a terminal, run `python -c "print({'momo', 'tea', 'samosa', 'lassi'})"` (Linux: `python3`) four or five times. The order changes between runs. Say "a set is a bag, not a queue". When order matters for printing or for checking an answer, use `sorted(s)`. Never write a printed set of strings on the board as *the* output.
- **`[ ]` vs `get()`.** Use a shop counter. `menu["pizza"]` is asking the shopkeeper, who stops everything and shouts "We don't have it!" (`KeyError`). `menu.get("pizza", 0)` is reading the menu board: no pizza, so the price is 0 and you carry on. Give one rule: *must exist, use `[ ]`; may be missing, use `get()`*. Also warn that `get()` with no default returns `None` quietly. The error then appears later, on a different line: `menu.get("pizza") * 2` gives `TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'`.
- **The `fromkeys` shared-list trap.** Use one water tank with a pipe to every hostel room. Pour water in from Room BCA, and Room BIT gets it too. `print(groups["BCA"] is groups["BIT"])` prints `True`: one list with two names. Students then ask why `dict.fromkeys(names, 0)` is safe. With `d["a"] += 1`, the key gets a **new** value, and the shared 0 is never changed (`{'a': 1, 'b': 0}`). `append` changes the shared object itself. The fix is in the notes: loop with `setdefault(key, [])`, or with `d[key] = []`.
- **Traversing nested dictionaries.** Students loop at the wrong level. Two errors are common. `for subject, mark in info.items():` loops over the student's fields instead of the marks. It unpacks `("name", "Sita")` without complaint and then fails at `total += mark`: `TypeError: unsupported operand type(s) for +=: 'int' and 'str'`. `for subject, mark in info["marks"]:` forgets `.items()` and gives `ValueError: too many values to unpack (expected 2)`. The cure is a type label. Add `print(type(roll), type(info))` as the first line of the outer loop and run it once, then delete it. Name each loop variable after **what it holds** (`info`, `marks`), and draw Figure 6.8 with a box per level. Each `for` "opens one box".
- **`{}` is not an empty set.** It is quick to fix, but it comes up every year in Q7-type exam questions. Ask "which came first in Python?" Dictionaries did, so they own `{}`.

## Assignment idea
**"Class result analyser"** (take-home or lab, 1 week)
Start from three lists in the same order: `names` (6 students), `python` and `maths` marks out of 100. Write `results.py` that:
1. Builds a nested dictionary `students` (roll 101, 102, ... to `{"name": ..., "marks": {"Python": ..., "Maths": ...}}`) using `zip()` and `enumerate(..., start=101)`.
2. Traverses it with nested loops and prints each student's total and average.
3. Makes a list of `(name, total)` tuples, prints a ranking with rank numbers (highest first), and then uses `zip(*...)` to print the names alone and the totals alone in rank order.
4. Uses sets to print, with `sorted()`, the students who scored below 40 in Python, below 40 in Maths, in both, and in exactly one.
5. Counts how many students got each grade (A: 80+, B: 60+, C: 40+, F: below 40) in a dictionary built with `get()`.
6. Includes 60-100 words explaining which collection was used for each part, and why.

Submit the program, one full sample run, and the explanation.

**Rubric (10 marks):** nested dictionary built correctly with `zip` (2); nested traversal with correct totals and averages (2); ranking sorted with a `lambda` key, and `zip(*)` used correctly (2); set operations correct and printed in sorted order (2); grade counts correct with `get()` (1); explanation justifies each choice (1).
