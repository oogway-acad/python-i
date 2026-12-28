# Unit 6: Tuples, Sets and Dictionaries — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 6.1 Creating tuples | 60 min | Medium | "brackets make a tuple"; a tuple holding a list | Bus stop record with a new tuple |
| 6.2–6.3 tuple(), built-ins, indexing and slicing | 60 min | Easy | `sorted(t)` returns a list; `t[4]` vs `t[4:5]` | Fee and month slices |
| 6.4 Sorting and traversing tuples | 60 min | Medium | the key only compares; unpacking with `enumerate` | Rank records with a `lambda` key |
| 6.5 zip() and zip(*) | 60 min | Hard | picturing where `zip(*pairs)` sends each element | Marksheet from three lists |
| 6.6a Sets and the set class | 60 min | Easy | `{}` is a dict; sets have no order | Remove repeats from a form |
| 6.6b Set operations, subsets, frozenset | 60 min | Medium | difference order; operators need sets | Two clubs: both / either / only |
| 6.7a Dictionaries: create, access, compare | 60 min | Medium | `d[k]` vs `get()`; `in` checks keys | Compare two price lists |
| 6.7b Dictionary methods, counting, traversing | 60 min | Medium | the `fromkeys` shared list | Count votes with `get()` |
| 6.7c Nested dictionaries and choosing a collection | 60 min | Hard | looping at the wrong level | Class result analyser |

**Needs from before:** Unit 5 lists, indexing, slicing, `sorted()` with `key=lambda`, `enumerate()`, functions that `return a, b`; Unit 4 `for` loops and `if`; Unit 2 immutable types. **Sets up:** Unit 7 (Files): lines read from a file are split into tuples, lists and dictionaries.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.1 Creating tuples

*60 min · Session 1 · Medium*

::: keyidea
A tuple is an ordered, **immutable** collection. **The commas make a tuple, not the brackets.** Pack values in, unpack them out, never change it in place.
:::

**Open with.** The college office story: a date of birth never changes, club lists need no repeats, records are found by roll number. Figure 6.1. Then the Ratnapark GPS point `(27.706, 85.315)`: two numbers that must never change by accident.

**Board example.** Write `(2 + 3) * 4` next to `(5)`: no one thinks the first bracket makes a tuple. At `>>>`: `type((5))` is `int`, `type((5,))` is `tuple`. Then `record = "Hari", 19, "BIT"` and `name, age, course = record` (Figure 6.2); the swap `x, y = y, x`; `a, b = (1, 2, 3)` gives `ValueError`.

**Ask the class.**

1. ConcepTest 1: `x = (5)`, `y = (5,)`, `print(x * 2, y * 2)` → **`10 (5, 5)`**. `(5, 5) (5, 5)` means they think brackets make a tuple; `(10,)` means they think `*` multiplies each element.
2. ConcepTest 2: `t = ([70, 85], "Sita")`. Which runs without error: `t[0] = [90]` · `t[0].append(90)` · `t.append(90)` · `{t: "first term"}`? → **`t[0].append(90)`**. The dict key choice means "tuple, so hashable"; a tuple holding a list has no hash.

::: misconception
"`(5)` is a one-element tuple." Never say "tuples use round brackets". Make the class point at the comma in every tuple you write: no comma, no tuple. `city = ("Kathmandu")` then `len(city)` gives 9, not 1. For the list inside a tuple, use locked lockers: you can put things into the **bag** in a locker, not swap the bag.
:::

**Check before moving on.** "Type of `("Pokhara")` and of `("Pokhara",)`?" (`str`; `tuple`)

**Assign.**

- **Easy:** Practice Q1, Q4.
- **Core:** The "Bus stop record": pack, unpack, then add the height 1400 with `stop + (1400,)` and show the original is unchanged. *Rubric (5): packing and unpacking (2), new tuple built, no assignment to an element (2), original printed unchanged (1).*
- **Stretch:** 6.1 "Check yourself" item 3: correct `dob = (2006, 5, 14)` to month 6 two ways, one using slices.

**Use.** Notes 6.1, Figures 6.1 and 6.2 · Exam: Q1, Q4, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.2–6.3 tuple(), built-ins, indexing and slicing

*60 min · Session 2 (lab) · Easy*

::: keyidea
`tuple()` locks any iterable into a tuple. The read-only tools (`len`, `max`, `min`, `sum`, `sorted`, `in`, `count`, `index`) all work on tuples, and indexing and slicing work exactly as on lists. **`sorted()` gives back a list**, and you can never assign to an index or slice.
:::

**Open with.** A week of Pokhara temperatures that will never change: do we need loops for the hottest, coldest and average? No: one line each.

**Board example.** At `>>>`: `tuple([70, 85, 90])`, `tuple("momo")` → `('m', 'o', 'm', 'o')`, `tuple(5)` → `TypeError: 'int' object is not iterable`. With `temps = (18, 21, 24, 23, 19, 24, 20)`: `max` 24, `temps.index(24)` 2, `temps.count(24)` 2, average 21.3. Then `months` (Figure 6.3): `months[2:5]` is `('Asar', 'Shrawan', 'Bhadra')`, `months[4]` is `'Bhadra'` but `months[4:5]` is `('Bhadra',)`; `months[20:30]` is `()`.

**Ask the class.**

1. "`t = (4, 1, 4, 9)`. What type is `sorted(t)`?" → **list, `[1, 4, 4, 9]`**. "tuple" means they think it sorts `t`; show `t.sort()` gives `AttributeError`.
2. "Why does a tuple have only two methods?" → **every other list method changes the list; a tuple cannot change**. A vague answer means immutability has not landed.
3. "`t[10]` fails but `t[10:20]` does not. Why?" → **an index must point to an element; a slice returns whatever exists, maybe `()`**.

::: misconception
"`t[2:5]` gives indices 2 to 5." The stop is never included: length is `stop - start`. Before each Enter in the lab, students tell their neighbour the answer first.
:::

**Check before moving on.** "`t = (4, 1, 4, 9)`. Write `t[1:3]`." (`(1, 4)`)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** The 6.3 Your turn on `fees` (semester 4, semesters 3 to 5, last two, every other fee), plus the 6.2 Your turn on `scores`. *Rubric (6): right expressions (1 each for the four fee parts), `scores` values correct (2).*
- **Stretch:** Slice `months` for the monsoon, the first half, and the last three reversed, checking each with `len()`.

**Use.** Notes 6.2, 6.3, Figure 6.3, functions table · Exam: Q5, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.4 Sorting and traversing tuples

*60 min · Session 3 · Medium*

::: keyidea
Tuples compare **element by element from the left**. To sort records by any part, give `sorted()` a `key=lambda` that returns that part; traverse with `for name, marks in ...`.
:::

**Open with.** Quiz results `[("Sita", 78), ("Hari", 91), ("Gita", 65)]`: print a ranking, highest first, with a rank number. How do you sort two-part records?

**Board example.** Show four comparisons; the class votes with hands before you reveal: `(2, 5) < (2, 7)` True; `(3, 0) < (2, 99)` False; `("Hari", 91) < ("Sita", 78)` True; `(1, 2) < (1, 2, 0)` True. Then Figure 6.4 and `sorted(results, key=lambda r: r[1])`: Sita stays before Anil at 78 (stable sort). The key `(-r[1], r[0])` puts Anil first. Finish with `for rank, (name, marks) in enumerate(results, start=1):`.

**Ask the class.**

1. "Is `("Ram", 50) < ("Ram", 45)` True?" → **False**: names tie, so 50 < 45 decides. "True" means they compare only the first element.
2. "What goes wrong in `for name, marks, roll in [("Sita", 78), ("Hari", 91)]:`?" → **`ValueError: not enough values to unpack (expected 3, got 2)`**. Missing this means unpacking counts are not secure.
3. "Canteen report: tea sells the most plates. Does it earn the most?" → **no, momo earns Rs 6000**. Shows the ranking depends on the key.

::: misconception
"`key=lambda r: r[1]` turns the records into marks." The key is used only to **compare**; `sorted()` returns the full original tuples in the new order. Print `by_marks` and point at the names still there.
:::

**Check before moving on.** "Sort `[("Om", 19), ("Uma", 22), ("Bal", 20)]` by age, oldest first." (`sorted(..., key=lambda r: r[1], reverse=True)`)

**Assign.**

- **Easy:** 6.4 "Check yourself" item 2 (sort by GPA, highest first).
- **Core:** Practice Q10: five (name, marks) tuples, ranked with rank numbers, and names with 60 or more via `filter()` and a lambda. *Rubric (5): list of tuples (1), sort with lambda key, highest first (2), rank via `enumerate` (1), filter correct (1).*
- **Stretch:** The 6.4 Your turn: rank the canteen `sales` by income with `lambda s: s[1] * s[2]` and give the order.

**Use.** Notes 6.4, Figure 6.4 · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5 zip() and zip(*)

*60 min · Session 4 (lab) · Hard*

::: keyidea
`zip(a, b)` pairs elements by position into tuples and **stops at the shortest**. `zip(*pairs)` does the reverse: it splits pairs back into separate tuples.
:::

**Open with.** A jacket zip joins two sides tooth by tooth. Two register lists, `names` and `marks`: we need pairs to sort or print together, and later the reverse. Figure 6.5.

**Board example.** Students type: `list(zip(names, marks))`, `dict(zip(names, marks))`, `for name, m in zip(...)`. Then `list(zip(["Sita", "Hari", "Gita"], [78, 91]))`: Gita vanishes silently; `strict=True` (Python 3.10+) raises `ValueError`. Run `list(z)` twice: the second is `[]`. Teach the star in **two steps, never one**: (1) `print(nums)` vs `print(*nums)`; (2) rewrite `zip(*[("Sita", 78), ("Hari", 91), ("Gita", 65)])` as `zip(("Sita", 78), ("Hari", 91), ("Gita", 65))`, circling first and second elements in two colours.

**Ask the class.**

1. ConcepTest 3: `letters, nums = zip(*pairs)`, `print(nums)` → **`(1, 2, 3)`**. `[1, 2, 3]` means they expect lists; `('b', 2)` means they ignored the star; `ValueError` is true only **without** the star, so let them try `zip(pairs)`.
2. "`list(zip("ab", [1, 2, 3]))`?" → **`[('a', 1), ('b', 2)]`**. An error answer means they expect `zip` to complain about lengths.

::: misconception
"`zip()` gives an error when lengths differ." It drops the extras silently. Physical fix for the star: three students hold a name card in the left hand and a mark card in the right; "zip star" means left cards to pile 1, right cards to pile 2.
:::

**Check before moving on.** "Split `menu = [("tea", 30), ("momo", 150)]` into `names` and `prices` in one line." (`names, prices = zip(*menu)`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** "Marksheet from three lists": totals with `zip`, rank with a lambda key, unzip with `zip(*ranked)`; add a fifth student. *Rubric (6): zip loop with totals (2), sorted highest first (2), unzip correct (2).*
- **Stretch:** Practice Q11, including what happens with unequal lengths.

**Use.** Notes 6.5, Figure 6.5 · Exam: Q3, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6a Sets and the set class

*60 min · Sessions 5–6 · Easy*

::: keyidea
A set is an **unordered** collection of **unique, hashable** values. `set()` is the only empty set; `{}` is an empty dictionary.
:::

**Open with.** Thirty students signed the coding-club form, some twice. How many *different* students joined? Say "a set is a bag, not a queue".

**Board example.** `{3, 1, 3, 2, 1}` gives `{1, 2, 3}`, length 3; `set([4, 4, 2, 2, 2])`; `type({})` is `dict`. Hashable: `{(0, 0), (1, 2)}` works, `{[1, 2], [3, 4]}` fails with `TypeError: unhashable type: 'list'` (link to 6.1). `s[0]` gives `'set' object is not subscriptable`. Methods table: `add`, `update`, `remove`, `discard`, `pop`, `clear`, `copy`. `s.discard(9)` is silent, `s.remove(9)` gives `KeyError: 9`.

**Ask the class.**

1. "Your screen shows `{'tea', 'momo'}`, your friend's `{'momo', 'tea'}`. Who is wrong?" → **neither: a set has no order**. "One of us" means they think sets keep or sort order.
2. "Remove 'Hari'; it does not matter if he is gone. Which method?" → **`discard()`**; `remove()` raises `KeyError` if missing.
3. "Why does `{[1, 2], [3]}` fail but `{(1, 2), (3,)}` work?" → **lists are mutable, so not hashable**.

::: misconception
"Sets sort themselves." `{3, 1, 2}` printing `{1, 2, 3}` fools them. Show `{100, 5, 9}` (it printed `{9, 100, 5}` on Python 3.12), then run `python -c "print({'momo', 'tea', 'samosa', 'lassi'})"` four or five times: the order changes. Never write a printed set of strings as *the* output; use `sorted(s)`.
:::

**Check before moving on.** "How do you make an empty set, and what does `{}` make?" (`set()`; an empty dict)

**Assign.**

- **Easy:** Practice Q7, Q2.
- **Core:** Turn `coding_form = [3, 7, 12, 3, 15, 21, 7, 9]` into a set, print how many different students joined and the sorted roll numbers, then `add`, `discard` and `remove` one each. *Rubric (5): set built (1), count right, 6 (1), sorted print (1), methods used correctly (2).*
- **Stretch:** Show why `pop()` on a set returns "some" element, and why you must not rely on which.

**Use.** Notes 6.6 (creating, hashable values, set class), methods table · Exam: Q2, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6b Set operations, subsets, frozenset

*60 min · Sessions 5–6 · Medium*

::: keyidea
`|` union, `&` intersection, `-` difference, `^` symmetric difference answer "either / both / only / exactly one". Each returns a **new** set.
:::

**Open with.** Which students are in both the coding club and the football club? Draw Figure 6.6 as three regions: only A, both, only B.

**Board example.** `A = {1, 2, 3, 4}`, `B = {3, 4, 5, 6}`: `A | B` all six, `A & B` `{3, 4}`, `A - B` `{1, 2}`, `B - A` `{5, 6}`, `A ^ B` `{1, 2, 5, 6}`. Then `A.union([2, 3])` works but `A | [2, 3]` is a `TypeError`: operators need a set on the right, methods take any iterable. Subsets: `{1, 2} <= {1, 2, 3}` True, `big < big` False, `{1, 2}.isdisjoint({3, 4})` True. `frozenset` has no `add` (`AttributeError`) and is hashable.

**Ask the class.**

1. "`A = {1, 2, 3}`, `B = {3, 4}`. `A - B` and `A ^ B`?" → **`{1, 2}`; `{1, 2, 4}`**. Mixing them up means the three regions are not clear.
2. "Is `A ^ B` equal to `(A | B) - (A & B)`?" → **yes: either set, but not both**.
3. "Coding club example: add roll 3 to `football`. Which lines change?" → **"Both clubs" gains 3 and "Exactly one" loses 3; the others stay the same** (3 was already in coding). Run it to check.

::: misconception
"`A - B` and `B - A` are the same." Order matters for difference; point at the left and right regions of Figure 6.6. For marking, accept set elements in any order, and write expected answers with `sorted(...)`.
:::

**Check before moving on.** "Students who paid fees **and** are on the exam list: which operator?" (`&`, intersection)

**Assign.**

- **Easy:** The 6.6 Your turn (`bca`, `bit`): `sorted()` of union, both differences, symmetric difference.
- **Core:** Practice Q8: all four operations with an example each, operator and method forms. *Rubric (5): four correct examples (1 each), both forms shown (1).*
- **Stretch:** Check with a subset test whether all chess members are in the coding club, and explain why a `frozenset` can be a dictionary key.

**Use.** Notes 6.6 (set operations, subsets, frozenset), Figure 6.6 · Interactive: Set operations · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.7a Dictionaries: create, access, compare

*60 min · Session 7 · Medium*

::: keyidea
A dictionary maps unique, **hashable keys** to values. Use `d[k]` when the key must exist and `get()` when it may be missing. `d[k] = v` both adds and updates.
:::

**Open with.** A momo menu with 30 items: "How much is buff chilli?" A list of tuples means checking every pair; a menu lets you look up the *name*. Figure 6.7.

**Board example.** Six ways to build a dict (literal, `{}`, keywords, list of pairs, `zip`, `fromkeys`). `{"tea": 25, "tea": 30}` is `{'tea': 30}`. Tuple keys work (`seats[(1, "B")]` is `'Hari'`); `{["Sita"]: 78}` fails. Live: `menu["pizza"]` → `KeyError`, `print(menu.get("pizza"))` → `None`, `menu.get("pizza", 0)` → 0, `30 in menu` → False. Comparing: `shop_a == shop_b` is True despite different order.

**Ask the class.**

1. ConcepTest 4: counting with `count[v] = count[v] + 1` → **`KeyError: 'tea'`**. `{'tea': 2, 'momo': 1}` means they expect missing keys to be 0: that is `get(v, 0)`, the fix.
2. "Is `{"a": 1, "b": 2} == {"b": 2, "a": 1}`?" → **True: order does not matter**. "False" carries list rules over.
3. "`menu = {"momo": 150, "tea": 30}`. Is `30 in menu`?" → **False: `in` checks keys**. Use `30 in menu.values()`.

::: misconception
"`get()` is always safer." Shop counter: `menu["pizza"]` is the shopkeeper shouting "We don't have it!"; `get` is reading the board. But `get()` with no default returns `None` quietly, and `menu.get("pizza") * 2` fails later with a `TypeError`. Rule: *must exist, `[ ]`; may be missing, `get()`*.
:::

**Check before moving on.** "`"pizza"` is not a key. What do `menu["pizza"]` and `menu.get("pizza", 0)` do?" (`KeyError`; returns 0)

**Assign.**

- **Easy:** Practice Q6, Q4.
- **Core:** "Comparing two price lists": same or not, new and removed items with key views, items whose price changed and by how much. *Rubric (6): `==` check (1), new and removed via `keys()` difference (2), common items via `&` (1), price changes correct (2).*
- **Stretch:** Explain why `{"a": 1} < {"a": 2}` is a `TypeError` but `==` works.

**Use.** Notes 6.7 (creating, accessing, adding, comparing), Figure 6.7 · Exam: Q4, Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.7b Dictionary methods, counting, traversing

*60 min · Session 8 (lab) · Medium*

::: keyidea
Count with `count[v] = count.get(v, 0) + 1`, group with `setdefault(key, []).append(...)`, and traverse with `for k, v in d.items()`.
:::

**Open with.** The canteen vote: `["momo", "chowmein", "momo", "thukpa", "momo", "chowmein"]`. Which dish won, and by how many?

**Board example.** Students type the methods code and label each output line from the table: `keys()` as a live view, `update`, `pop("Ram", "not found")`, `popitem()` removes Anil (last inserted), `setdefault`, `copy` survives `clear`. Trace the first three votes: `{'momo': 3, 'chowmein': 2, 'thukpa': 1}`. Group courses with `setdefault`. Traverse `menu` three ways; sort by value with `sorted(menu.items(), key=lambda kv: kv[1])`. Then the `stock` loop that deletes: `RuntimeError: dictionary changed size during iteration`; fix with `for item in list(stock):`.

**Ask the class.**

1. "`d = {"x": 1}; d.update({"x": 5, "y": 2}); print(d.popitem(), d)`?" → **`('y', 2) {'x': 5}`**. Another item means they think `popitem` is random or first.
2. "A `for` loop over a dictionary visits what?" → **the keys, in insertion order**.
3. "`backup = marks` vs `backup = marks.copy()`?" → **the first is a second name for the same dict (aliasing)**.

::: misconception
"`dict.fromkeys(courses, [])` gives each course its own list." It is **one** list shared by every key. Water tank analogy: one tank, a pipe to every room. Run `print(groups["BCA"] is groups["BIT"])` → `True`. `fromkeys(names, 0)` is safe because `+= 1` gives a key a new value; `append` changes the shared object.
:::

**Check before moving on.** "Complete: `count[v] = ______ + 1`." (`count.get(v, 0)`)

**Assign.**

- **Easy:** Count the letters of your own name with a dictionary and `get()`.
- **Core:** Practice Q9: five dictionary methods, each with a short example and its output. *Rubric (5): one mark per correct method with a working example.*
- **Stretch:** Remove every out-of-stock item from `stock` safely, and explain why the direct loop fails.

**Use.** Notes 6.7 (methods table, counting, traversing) · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.7c Nested dictionaries and choosing a collection

*60 min · Session 9 (lab) · Hard*

::: keyidea
A nested dictionary stores records: chain keys from the outside in (`students[102]["marks"]["Python"]`), and use one loop per level. Choose a collection by what you must **do**: Figure 6.9.
:::

**Open with.** Figure 6.8 with a box per level. Each `for` "opens one box". Name each loop variable after what it holds (`info`, `marks`).

**Board example.** Type `students`, reach three values, add a subject and a student. Shallow copy: `b = a.copy()`, `b["Sita"]["Python"] = 99` changes `a`. Run the student report: Sita and Gita tie at 81.0; `avg > best_avg` keeps Sita, `>=` makes Gita win. Add `print(type(roll), type(info))` as the first outer-loop line once.

**Ask the class.**

1. "Hari's Python mark?" → **`students[102]["marks"]["Python"]`, 91**. A wrong level shows they cannot see the nesting.
2. "`for subject, mark in info["marks"]:` fails. Why?" → **missing `.items()`; `ValueError: too many values to unpack`**. Looping `info.items()` instead fails at `total += mark` with `TypeError`.

::: misconception
Looping at the wrong level. Students unpack `("name", "Sita")` from `info.items()` and only fail at the addition. The type-label line shows which box each variable holds.
:::

**In-class activity (14 min, pairs at one machine).** "Which collection?": for each card, type, one creating line at `>>>`, one reason from Figure 6.9. Week days · library scans, some twice · district code to name · online cart · exam seat at row 1, seat A · fees paid **and** on exam list. (*tuple, set, dict, list, dict with tuple keys, set `&` → `[101, 104]`*) Follow-up: try the key `[1, "A"]`: `unhashable type: 'list'`.

**Check before moving on.** "Phone number per student, looked up by roll number: which collection?" (dict: look up by key)

**Assign.**

- **Easy:** Practice Q12.
- **Core:** "Class result analyser" (1 week): nested dict via `zip` and `enumerate`, totals, ranking with `zip(*)`, sets for below-40, grade counts with `get()`, 60-100 word justification. *Rubric (10): nested dict (2), traversal (2), ranking and `zip(*)` (2), sets sorted (2), grade counts (1), explanation (1).*
- **Stretch:** Practice Q13 or Q15.

**Use.** Notes 6.7 (nested, choosing), Figures 6.8 and 6.9 · Interactive: Walking through a nested dictionary · Exam: Q12, Q13, Q15.
