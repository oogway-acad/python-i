# Unit 6: Tuples, Sets and Dictionaries

## Learning objectives
By the end of this unit you will be able to:

1. Create tuples, including empty and one-element tuples, pack and unpack them, and explain what immutability means for a tuple. *(Remember, Understand)*
2. Use `tuple()`, the built-in functions `len`, `max`, `min`, `sum` and `sorted`, the methods `count` and `index`, indexing and slicing to get information from a tuple. *(Apply)*
3. Sort a list of tuples with `sorted()` and a `lambda` key, and traverse it with unpacking in a `for` loop. *(Apply)*
4. Combine collections with `zip()` and separate them again with `zip(*...)`, predicting the result when lengths differ. *(Apply, Analyse)*
5. Create sets and use their methods and the operations union, intersection, difference, symmetric difference, subset and superset to solve problems. *(Apply)*
6. Create, access, change, compare and traverse dictionaries and nested dictionaries with the methods of the `dict` class. *(Apply, Analyse)*
7. Choose between a list, tuple, set and dictionary for a task, and justify the choice. *(Evaluate)*
8. Write short programs that store and report records (for example student marks) with these collections. *(Create)*

## Before you start
This unit uses ideas from earlier units:

- Lists, indexing from 0, negative indices, slicing `[start:stop:step]`, and the built-in functions `len`, `max`, `min`, `sum` and `sorted` (Unit 5, topics 5.7 to 5.10).
- `lambda` functions and the `key` parameter of `sorted()` (Unit 5, topic 5.6).
- `for` loops, `if`-`elif`-`else`, `break` and `continue` (Unit 4, Control Statements).
- Mutable and immutable types, and the `TypeError` you get when you try to change a string (Unit 2, topic 2.2).

::: check
1. `marks = [55, 72, 90, 64]`. What are `marks[1:3]` and `marks[-1]`? (Unit 5)
2. What does this code print? (Unit 4)

    ```python
    for n in [3, 8, 5, 10]:
        if n % 2 == 1:
            continue
        print(n)
    ```

3. What does `sorted(["Sita", "Om", "Hari"], key=len)` return, and why does `"Sita"` come before `"Hari"`? (Unit 5)
:::

## The big picture
Your college office keeps information about every student. Some of it never changes, such as a date of birth: (2006, 5, 14). Some of it must have no repeats, such as the list of clubs a student joined: if Sita joins the coding club twice by mistake, she is still in it only once. And most of it must be found *quickly by a name or number*: "What is the phone number of roll number 23?" A list can store all of this, but it is the wrong tool each time. With a list, a date can be changed by accident, repeats creep in, and finding roll number 23 means searching through the whole list.

Python has three more collection types made for these jobs. A **tuple** is a fixed, ordered group of values. A **set** keeps only unique values. A **dictionary** finds a value by its key, as you find a word's meaning in a dictionary. In this unit you will learn all three, and how to choose the right one. Real programs, such as an online shop, a bank or a mobile app, use them on every screen.

```mermaid
%% caption: Figure 6.1 — Concept map of Unit 6
mindmap
  root((Unit 6))
    Tuples
      Creating, packing
      tuple and functions
      Indexing, slicing
      Sorting, traversing
    zip
      zip combines
      zip star separates
    Sets
      Unique, no order
      Methods
      Union, intersection
    Dictionaries
      Key and value
      Methods
      Comparing
      Nested records
```

A note on error messages: every error shown in this unit comes from Python 3.12. Newer versions sometimes add a few words to the message, but the error type (for example `TypeError`) is the same.

## 6.1 Creating Tuples
The GPS position of Kathmandu's Ratnapark bus stop is about latitude 27.706 and longitude 85.315. These two numbers belong together, always in this order, and a program should never change one of them by accident. A list `[27.706, 85.315]` could be changed by any line of code. Is there a collection that is locked after it is made?

::: definition
A **tuple** is an ordered collection of values that cannot be changed after it is created. It is usually written as values separated by commas inside round brackets, such as `(27.706, 85.315)`.

Each value in a tuple is called an **element** (or **item**).
:::

In plain words: a tuple is like a list that is locked. You can read it, but you cannot add, remove or replace its elements.

### Ways to create a tuple

```python
location = (27.706, 85.315)           # two floats
student = ("Sita", 21, "BCA", 3.6)    # elements of different types
empty = ()                            # an empty tuple
days = "Sun", "Mon", "Tue"            # brackets are optional: commas make it
nested = ((1, 2), (3, 4))             # a tuple of tuples

print(location)
print(student)
print(empty, len(empty))
print(days, type(days))
print(nested)
```

```text
(27.706, 85.315)
('Sita', 21, 'BCA', 3.6)
() 0
('Sun', 'Mon', 'Tue') <class 'tuple'>
((1, 2), (3, 4))
```

Look at `days`: there are no brackets, but Python still made a tuple. **The commas make a tuple, not the brackets.** The brackets only group the values and make the code easier to read, so always write them.

### The one-element trap
What is `(5)`? In maths, brackets only group: `(5)` is just 5. Python follows the same rule. To make a tuple with one element, you need a comma after it:

```python
>>> a = (5)
>>> type(a)
<class 'int'>
>>> b = (5,)
>>> type(b)
<class 'tuple'>
>>> c = "momo",
>>> c
('momo',)
```

`(5)` is the integer 5. `(5,)` is a tuple with one element. When Python shows a one-element tuple, it also prints the comma.

### Packing and unpacking

::: definition
**Packing** means putting several values into one tuple, for example `t = 10, 20, 30`.

**Unpacking** means taking the elements of a tuple (or a list) out into separate variables in one line, for example `a, b, c = t`. The number of variables must equal the number of elements.

**Extended unpacking** puts a star before one variable, such as `first, *rest = t`; that variable collects all the remaining elements into a list.
:::

```mermaid
%% caption: Figure 6.2 — Packing and unpacking a tuple
flowchart LR
  A["'Hari', 19, 'BIT'"] -->|packing| T["record (tuple)"]
  T -->|unpacking| N["name = 'Hari'"]
  T --> G["age = 19"]
  T --> C["course = 'BIT'"]
```

```python
record = "Hari", 19, "BIT"      # packing: three values into one tuple
name, age, course = record      # unpacking: one tuple into three names
print(name)
print(age + 1)
print(course)

# the swap trick from Unit 5 is packing and unpacking together
x, y = 5, 9
x, y = y, x                     # right side packs (9, 5), left side unpacks
print(x, y)
```

```text
Hari
20
BIT
9 5
```

Figure 6.2 shows both directions. In the swap line, Python first packs the right side into a temporary tuple `(9, 5)`, then unpacks it into `x` and `y`. This is also how a function returns two values (Unit 5, topic 5.2): `return total, average` packs a tuple, and `t, a = f()` unpacks it.

If the counts do not match, Python stops with a `ValueError` (an error raised when a value has the right type but is not suitable):

```python
>>> a, b = (1, 2, 3)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: too many values to unpack (expected 2)
```

With extended unpacking, the starred variable collects "all the rest" into a list:

```python
>>> first, *rest = (70, 85, 90, 64)
>>> first
70
>>> rest
[85, 90, 64]
```

### Immutability: a tuple cannot be changed
In Unit 2 you met **immutable** types: types whose objects cannot be changed after they are created. A tuple is immutable. Replacing, adding or removing an element is an error:

```python
>>> location = (27.706, 85.315)
>>> location[0] = 28.0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
>>> location.append(1400)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'tuple' object has no attribute 'append'
```

An `AttributeError` means the object has no method or value with that name. Tuples have no `append`, `remove`, `insert` or `sort`.

If you really need a different tuple, you build a **new** one and give it the old name. The old tuple itself is never changed:

```python
location = (27.706, 85.315)
location = location + (1400,)   # + joins two tuples into a new tuple
print(location)
```

```text
(27.706, 85.315, 1400)
```

### A tuple that contains a list
A tuple's elements can never be replaced. But an element can itself be mutable, such as a list. That list can still change *inside* the tuple:

```python
>>> t = ([70, 85], "Sita")
>>> t[0].append(90)
>>> t
([70, 85, 90], 'Sita')
>>> t[0] = [1]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
```

`t[0].append(90)` works because it does not change the tuple. The tuple still holds the same list object as before; only the inside of that list changed. `t[0] = [1]` fails, because it tries to put a different object into the tuple.

::: definition
A value is **hashable** if Python can compute a fixed number from it, called its **hash**, that never changes. Only hashable values can be dictionary keys or set elements. Numbers, strings, and tuples whose elements are all hashable (numbers, strings, or tuples of these) are hashable. A list is not hashable, and neither is a tuple that contains a list. Topic 6.6 explains why.
:::

The built-in function `hash()` shows this:

```python
>>> hash((27, 85)) == hash((27, 85))
True
>>> t = ([70, 85], "Sita")
>>> hash(t)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
>>> marks = {t: "first term"}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

The tuple `(27, 85)` holds only numbers, so it has a fixed hash. The tuple `t` holds a list, which could change, so it has no hash and cannot be a dictionary key.

### Why use a tuple instead of a list?
- **Safety.** Data that must not change (a date of birth, GPS position, the 7 days of the week) is protected from accidental changes.
- **Meaning.** A tuple says "these values belong together as one record", such as (name, age, course).
- **Dictionary keys and set elements.** A tuple whose elements are all hashable (numbers, strings, or tuples of these) can be a dictionary key or a set element (topics 6.6 and 6.7). A list cannot, and neither can a tuple that contains a list.
- **Returning several values** from a function, as you saw in Unit 5.

::: {.example title="A bus stop record"}
A bus app for Kathmandu's city routes stores each stop as a tuple (name, latitude, longitude). Write code that stores one stop, prints its parts with labels, and then adds the stop's height above sea level (about 1400 m) without breaking the rule that tuples cannot change.

1. **Choose the type.** A stop's position never changes, so a tuple protects it.
2. **Pack the record:** `stop = ("Ratnapark", 27.706, 85.315)`.
3. **Unpack it** into three named variables, so the code reads clearly.
4. **Add the height.** `stop[3] = 1400` or `stop.append(1400)` would be an error. Instead, join `stop` with the one-element tuple `(1400,)` to build a **new** tuple, and store it under a new name.
5. **Unpack the new record** into four names; four variables now match four elements.

```python
stop = ("Ratnapark", 27.706, 85.315)    # step 2: pack
name, lat, lon = stop                   # step 3: unpack
print("Stop:", name)
print("Latitude:", lat, "Longitude:", lon)

full = stop + (1400,)                   # step 4: a new tuple
name, lat, lon, height = full           # step 5: four names, four elements
print(full, len(full))
print("Height:", height, "m")
print(stop)                             # the original is unchanged
```

```text
Stop: Ratnapark
Latitude: 27.706 Longitude: 85.315
('Ratnapark', 27.706, 85.315, 1400) 4
Height: 1400 m
('Ratnapark', 27.706, 85.315)
```

The last line proves that the original tuple was never changed: `+` made a new one.
:::

::: try
`price_list = ("tea", 30), ("coffee", 80)` is one line of code. Step 1: count the top-level commas. There is one comma between the two bracketed pairs, so `price_list` is packed into a tuple of two elements. Now answer: what is `len(price_list)`, what is `price_list[1]`, and what do `item, price = price_list[0]` put into `item` and `price`?
:::

::: misconception
"`(5)` is a tuple with one element, because it has round brackets." It is tempting because tuples are usually shown in round brackets. But brackets only group; the comma makes the tuple. `(5)` is the integer 5, and `(5,)` is a one-element tuple. The same trap hides in `t = ("Kathmandu")`, which is just a string.
:::

::: keyidea
A tuple is an ordered, immutable collection made by commas; you can pack values into it and unpack them out, but you can never change it in place.
:::

::: check
1. Which of these are tuples: `(7)`, `(7,)`, `7, 8`, `()`, `[7]`? Explain each.
2. Explain, step by step, how `a, b = b, a` swaps two values.
3. A programmer writes `dob = (2006, 5, 14)` and later `dob[1] = 6`. What happens, and how could the program store the corrected date?
4. Can a tuple ever change? Explain with `t = ([1], 2)`.
:::

## 6.2 tuple() function, Inbuilt functions for tuples
You have a list of the week's temperatures that you will never change again, and you want the hottest, the coldest and the average. Do you need to write loops, or can Python do it in one line?

::: definition
An **iterable** is any object whose elements Python can go through one by one, for example in a `for` loop. Lists, tuples, strings, `range()`, sets and dictionaries are iterables. An integer is not.

The **`tuple()` function** creates a new tuple from an iterable. With no argument, it returns an empty tuple.
:::

In plain words: `tuple()` takes something you can loop over and locks its elements into a tuple.

### The tuple() function

```python
print(tuple([70, 85, 90]))      # from a list
print(tuple("momo"))            # from a string: one element per character
print(tuple(range(1, 6)))       # from a range
print(tuple())                  # empty tuple
marks = [70, 85]
t = tuple(marks)
marks.append(99)                # change the list...
print(marks, t)                 # ...the tuple is a separate copy
```

```text
(70, 85, 90)
('m', 'o', 'm', 'o')
(1, 2, 3, 4, 5)
()
[70, 85, 99] (70, 85)
```

The last line shows that `tuple()` makes a new, separate object: changing the list later does not change the tuple. The opposite function, `list(t)`, turns a tuple into a list when you do need to change it.

`tuple()` needs an iterable. An integer is a single value, not a collection, so this fails:

```python
>>> tuple(5)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'int' object is not iterable
```

### Built-in functions that work on tuples
The built-in functions you used with lists in Unit 5 also work on tuples, because they only *read* the elements:

```python
temps = (18, 21, 24, 23, 19, 24, 20)    # Pokhara, one week, in °C
print(len(temps))              # number of elements
print(max(temps), min(temps))  # largest and smallest
print(sum(temps))              # total
print(round(sum(temps) / len(temps), 2))   # average
print(sorted(temps))           # a NEW LIST in increasing order
print(24 in temps, 30 in temps)            # membership
```

```text
7
24 18
149
21.29
[18, 19, 20, 21, 23, 24, 24]
True False
```

Notice that `sorted()` always returns a **list**, even when you give it a tuple. If you want a sorted tuple, wrap it: `tuple(sorted(temps))`. Topic 6.4 uses this.

### Tuple methods: count() and index()

::: definition
A **method** is a function that belongs to an object. You call it with a dot after the object, such as `temps.count(24)`.
:::

Because a tuple cannot change, it has only two methods, and neither changes the tuple:

- `t.count(x)` returns how many times `x` appears in `t`.
- `t.index(x)` returns the index (position) of the **first** `x`. If `x` is not in `t`, it raises a `ValueError`.

```python
>>> temps = (18, 21, 24, 23, 19, 24, 20)
>>> temps.count(24)
2
>>> temps.index(24)
2
>>> temps.index(30)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: tuple.index(x): x not in tuple
```

Check with `in` before calling `index()` if the value might be missing.

### Joining and repeating
Like lists, tuples support `+` (join two tuples into a new one) and `*` (repeat):

```python
>>> (1, 2) + (3,)
(1, 2, 3)
>>> ("ha",) * 3
('ha', 'ha', 'ha')
```

| Function or method | What it returns | Example with `t = (4, 1, 4, 9)` |
|---|---|---|
| `len(t)` | number of elements | `4` |
| `max(t)`, `min(t)` | largest, smallest element | `9`, `1` |
| `sum(t)` | total of numbers | `18` |
| `sorted(t)` | new sorted **list** | `[1, 4, 4, 9]` |
| `tuple(x)` | new tuple from iterable `x` | `tuple([1, 2])` is `(1, 2)` |
| `t.count(x)` | how many times `x` appears | `t.count(4)` is `2` |
| `t.index(x)` | index of first `x` | `t.index(9)` is `3` |
| `x in t` | `True` or `False` | `9 in t` is `True` |

::: {.example title="Weekly temperature report"}
A weather club at your college records one week of temperatures in Pokhara, starting on Sunday: 18, 21, 24, 23, 19, 24, 20 °C. Report the hottest temperature, the first day it happened, how many days reached it, and the average.

1. **Choose the type.** Last week's readings will never change, so store them in a tuple. Store the day names in a second tuple in the same order.
2. **Hottest:** `max(temps)`.
3. **First day it happened:** `temps.index(hottest)` gives the position; the same position in `days` gives the name.
4. **How many days:** `temps.count(hottest)`.
5. **Average:** `sum(temps) / len(temps)`, rounded to 1 decimal place.

```python
days = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
temps = (18, 21, 24, 23, 19, 24, 20)

hottest = max(temps)                       # step 2
first = days[temps.index(hottest)]         # step 3
times = temps.count(hottest)               # step 4
average = round(sum(temps) / len(temps), 1)  # step 5

print("Hottest:", hottest, "°C, first on", first)
print("Days at", hottest, "°C:", times)
print("Average:", average, "°C")
```

```text
Hottest: 24 °C, first on Tue
Days at 24 °C: 2
Average: 21.3 °C
```

The total is 149, and 149 / 7 = 21.28..., which rounds to 21.3.
:::

::: try
`scores = (45, 78, 92, 78, 60)` are one student's five test scores. Step 1: `len(scores)` is 5 and `sum(scores)` is 353. Now find the average, the position of the first 78, how many times 78 appears, and the value of `tuple(sorted(scores))`.
:::

::: misconception
"`sorted(t)` sorts the tuple `t`" or "I can call `t.sort()`." Both are tempting because lists have `sort()`. But a tuple is immutable, so it has no `sort()` method (`AttributeError`), and `sorted(t)` does not change `t`: it returns a new **list**. Use `t = tuple(sorted(t))` if you need a sorted tuple.
:::

::: keyidea
`tuple()` turns any iterable into a tuple, and the read-only tools (`len`, `max`, `min`, `sum`, `sorted`, `in`, `count`, `index`) all work on tuples, but `sorted()` gives back a list.
:::

::: check
1. What do `tuple("abc")` and `tuple(3)` give? Explain the difference.
2. Why does a tuple have only two methods while a list has many?
3. `t = (5, 3, 5, 1)`. Write the values of `t.count(5)`, `t.index(5)`, `sorted(t)` and `type(sorted(t))`.
:::

## 6.3 Indexing and Slicing
The Nepali calendar has 12 months in a fixed order. Your program needs the third month, the last month, and the three months of the monsoon. Can you reach inside a tuple the same way you reached inside a list?

::: definition
An **index** is the position number of an element. The first element has index 0. A **negative index** counts from the end: `-1` is the last element.

A **slice** `t[start:stop:step]` is a new tuple holding the elements from index `start` up to, but **not including**, index `stop`, taking every `step`-th element.
:::

In plain words: indexing and slicing work on tuples exactly as they do on lists (Unit 5, topics 5.8 and 5.9). The only difference is that the result of a slice is a tuple, and you can only read, never assign.

### Indexing

```mermaid
%% caption: Figure 6.3 — Positive and negative indices of a tuple
flowchart LR
  A["'Baisakh'<br/>0 or -12"] --- B["'Jestha'<br/>1 or -11"] --- C["'Asar'<br/>2 or -10"] --- D["..."] --- E["'Falgun'<br/>10 or -2"] --- F["'Chaitra'<br/>11 or -1"]
```

```python
months = ("Baisakh", "Jestha", "Asar", "Shrawan", "Bhadra", "Asoj",
          "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra")
print(len(months))
print(months[0])        # first
print(months[2])        # third
print(months[-1])       # last
print(months[-2])       # second last
print(months[len(months) - 1])   # also the last
```

```text
12
Baisakh
Asar
Chaitra
Falgun
Chaitra
```

Figure 6.3 shows both numberings. For a tuple of length $n$, the positive indices go from $0$ to $n-1$ and the negative indices from $-1$ to $-n$. Here $n = 12$. An index outside this range gives an `IndexError`:

```python
>>> months = ("Baisakh", "Jestha", "Asar")
>>> months[3]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: tuple index out of range
```

### Slicing

```python
months = ("Baisakh", "Jestha", "Asar", "Shrawan", "Bhadra", "Asoj",
          "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra")
print(months[2:5])      # index 2, 3, 4  (5 is not included)
print(months[:3])       # from the start up to index 2
print(months[9:])       # from index 9 to the end
print(months[::3])      # every third month
print(months[::-1][:2]) # reversed, then the first two
print(months[4:5])      # a slice of length 1 is still a tuple
print(months[20:30])    # slices never raise IndexError
```

```text
('Asar', 'Shrawan', 'Bhadra')
('Baisakh', 'Jestha', 'Asar')
('Magh', 'Falgun', 'Chaitra')
('Baisakh', 'Shrawan', 'Kartik', 'Magh')
('Chaitra', 'Falgun')
('Bhadra',)
()
```

Rules to remember (the same as for lists):

- A missing `start` means "from the beginning"; a missing `stop` means "to the end".
- `stop` is not included, so `t[2:5]` has $5 - 2 = 3$ elements.
- A negative `step` goes backwards: `t[::-1]` is the tuple reversed.
- A slice outside the range gives an empty tuple, not an error.
- A slice **always** gives a new tuple, even if it has one element: `months[4:5]` is `('Bhadra',)`, but `months[4]` is the string `'Bhadra'`.

### Tuples inside tuples
When an element is itself a tuple, use two indices: the first picks the inner tuple, the second picks inside it.

```python
>>> results = (("Sita", 78), ("Hari", 91), ("Gita", 65))
>>> results[1]
('Hari', 91)
>>> results[1][0]
'Hari'
>>> results[-1][1]
65
```

### You can read a slice, but not assign to one
With a list you can even assign to a slice: after `marks = [55, 72, 90]`, the line `marks[0:2] = [1, 2]` makes `marks` equal to `[1, 2, 90]`. With a tuple, it is a `TypeError`, for the same reason as `t[0] = 1`: the tuple is immutable.

```python
>>> t = (10, 20, 30)
>>> t[0:2] = (1, 2)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
```

::: {.example title="Seasons from the month tuple"}
In Nepal, the monsoon months are roughly Asar, Shrawan and Bhadra. Use slicing to print the monsoon months, the first half of the year, and the year in reverse order of the last three months.

1. **Find the indices.** Asar is index 2, Bhadra is index 4. The slice must stop *after* Bhadra, so `stop` is 5: `months[2:5]`.
2. **First half:** 6 months from the start, so `months[:6]` (indices 0 to 5).
3. **Last three, reversed:** `months[-3:]` gives the last three; adding `[::-1]` reverses them.
4. **Count** the elements with `len()` to check each slice.

```python
months = ("Baisakh", "Jestha", "Asar", "Shrawan", "Bhadra", "Asoj",
          "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra")
monsoon = months[2:5]                 # step 1
first_half = months[:6]               # step 2
last_three_rev = months[-3:][::-1]    # step 3
print("Monsoon:", monsoon, len(monsoon))
print("First half:", first_half, len(first_half))
print("Last three reversed:", last_three_rev)
```

```text
Monsoon: ('Asar', 'Shrawan', 'Bhadra') 3
First half: ('Baisakh', 'Jestha', 'Asar', 'Shrawan', 'Bhadra', 'Asoj') 6
Last three reversed: ('Chaitra', 'Falgun', 'Magh')
```
:::

::: try
`fees = (12000, 15000, 15000, 18000, 20000, 22000)` are a college's fees for semesters 1 to 6. Step 1: semester 1 is index 0, so semester $k$ is index $k - 1$. Now write the expressions for (a) the fee of semester 4, (b) the fees of semesters 3 to 5 as a tuple, (c) the last two fees, and (d) every other fee starting with semester 1. Give their values.
:::

::: misconception
"`t[2:5]` gives the elements at index 2, 3, 4 and 5." It is tempting because 5 is written in the slice. The `stop` index is never included, so `t[2:5]` gives indices 2, 3 and 4 only. A quick check: the length of a slice with step 1 is `stop - start`.
:::

::: keyidea
Indexing and slicing work on tuples exactly as on lists, except that a slice is a new tuple and you can never assign to an index or slice.
:::

::: check
1. For `t = ("a", "b", "c", "d", "e")`, write `t[1]`, `t[-2]`, `t[1:4]`, `t[::2]` and `t[3:3]`.
2. Explain the difference between `t[4]` and `t[4:5]`.
3. `t[10]` gives an error but `t[10:20]` does not. Why?
:::

## 6.4 Sort tuples, Traverse Tuples from a list
After a college quiz, the results are stored as a list of tuples: `[("Sita", 78), ("Hari", 91), ("Gita", 65)]`. You need to print a ranking from the highest mark to the lowest, with a rank number before each name. How do you sort records that have two parts, and how do you loop through them neatly?

::: definition
**Sorting** means arranging elements in order, usually increasing (ascending) or decreasing (descending).

**Traversing** a collection means visiting each of its elements once, usually with a `for` loop, to read or process it.

A **key function** is a function given to `sorted()` with `key=`. Python calls it on each element and sorts the elements by the values it returns.

A sort is **stable** if elements with equal keys keep their original order. Python's `sorted()` and `sort()` are stable.
:::

In plain words: to sort records, you tell Python *which part* of each record to compare; to traverse them, you loop and unpack each record into named variables.

### Sorting a tuple
A tuple cannot be sorted in place, so you use `sorted()`, which returns a list, and convert back if needed:

```python
prices = (120, 30, 250, 80)
print(sorted(prices))                    # list, increasing
print(sorted(prices, reverse=True))      # list, decreasing
print(tuple(sorted(prices)))             # back to a tuple
print(prices)                            # the original is unchanged
```

```text
[30, 80, 120, 250]
[250, 120, 80, 30]
(30, 80, 120, 250)
(120, 30, 250, 80)
```

### How Python compares two tuples
Before sorting tuples *of tuples*, you need to know how Python compares two tuples. It compares them **element by element from the left**, like words in a dictionary (Unit 3). The first pair of elements that differ decides. If one tuple runs out first, the shorter one is smaller.

```python
>>> (2, 5) < (2, 7)        # first elements equal, so 5 < 7 decides
True
>>> (3, 0) < (2, 99)       # 3 > 2 decides; the rest is not looked at
False
>>> ("Hari", 91) < ("Sita", 78)   # "Hari" < "Sita" decides
True
>>> (1, 2) < (1, 2, 0)     # the shorter tuple is smaller
True
```

So `sorted()` on a list of tuples sorts by the **first** element, and uses the second element only to break ties:

```python
results = [("Sita", 78), ("Hari", 91), ("Gita", 65), ("Anil", 78)]
print(sorted(results))     # by name (first element)
```

```text
[('Anil', 78), ('Gita', 65), ('Hari', 91), ('Sita', 78)]
```

### Sorting by another element with key=lambda
To sort by marks (the second element), give a key function that returns the marks. As in Unit 5, topic 5.6, a `lambda` is the shortest way:

```mermaid
%% caption: Figure 6.4 — How sorted() uses a key
flowchart LR
  A["('Sita', 78)"] --> K["key: r[1]"]
  B["('Hari', 91)"] --> K
  C["('Gita', 65)"] --> K
  K --> V["78, 91, 65"]
  V --> S["sort by these"]
  S --> R["Gita, Sita, Hari"]
```

```python
results = [("Sita", 78), ("Hari", 91), ("Gita", 65), ("Anil", 78)]
by_marks = sorted(results, key=lambda r: r[1])                 # low to high
top_first = sorted(results, key=lambda r: r[1], reverse=True)  # high to low
print(by_marks)
print(top_first)
# ties: highest marks first, then alphabetical by name
ranked = sorted(results, key=lambda r: (-r[1], r[0]))
print(ranked)
```

```text
[('Gita', 65), ('Sita', 78), ('Anil', 78), ('Hari', 91)]
[('Hari', 91), ('Sita', 78), ('Anil', 78), ('Gita', 65)]
[('Hari', 91), ('Anil', 78), ('Sita', 78), ('Gita', 65)]
```

As Figure 6.4 shows, the key function turns each record into one value (`r[1]`, the marks), and Python sorts the records by those values. Look at the tie between Sita and Anil, both 78. `sorted()` is stable: records with equal keys keep their original order, so Sita stays before Anil in `by_marks`. With `reverse=True`, the stable order is also kept for ties, so Sita is still before Anil. In the last line the key is a tuple `(-marks, name)`. The minus sign makes higher marks come first; when marks are equal, the name decides, so Anil comes before Sita.

A list of tuples is a list, so it also has the `sort()` method, which changes the list in place: `results.sort(key=lambda r: r[1])`.

### Traversing a list of tuples
You can loop over a list of tuples and index each tuple, but **unpacking in the `for` line** is clearer:

```python
results = [("Sita", 78), ("Hari", 91), ("Gita", 65)]

for r in results:                 # way 1: index each tuple
    print(r[0], "scored", r[1])

for name, marks in results:       # way 2: unpack in the for line
    print(name, "scored", marks)
```

```text
Sita scored 78
Hari scored 91
Gita scored 65
Sita scored 78
Hari scored 91
Gita scored 65
```

In way 2, each tuple is unpacked into `name` and `marks` at the start of every **iteration** (one pass through the loop body). Both loops print the same thing, but way 2 tells the reader what each part means.

You met `enumerate()` in Unit 5, topic 5.10. It gives `(index, element)` tuples. When the element is itself a tuple, unpack it with brackets:

```python
results = [("Hari", 91), ("Sita", 78), ("Gita", 65)]
for rank, (name, marks) in enumerate(results, start=1):
    print(rank, name, marks)
```

```text
1 Hari 91
2 Sita 78
3 Gita 65
```

::: {.example title="Canteen best-seller report"}
The college canteen records one day's sales as a list of (item, plates sold, price in Rs) tuples. Print the items from the best seller to the worst, with rank and income, and the total income.

1. **Data:** a list of 3-element tuples. A list, because the day's list may grow; tuples, because each record is fixed.
2. **Sort** by plates sold (index 1), highest first: `sorted(sales, key=lambda s: s[1], reverse=True)`.
3. **Traverse** with `enumerate(..., start=1)` and unpack each record into `item, plates, price`.
4. **Income** for each item is `plates * price`; add it to a running total.

```python
sales = [("chowmein", 25, 120), ("momo", 40, 150),
         ("samosa", 60, 25), ("tea", 90, 30)]

ranking = sorted(sales, key=lambda s: s[1], reverse=True)   # step 2
total = 0
for rank, (item, plates, price) in enumerate(ranking, start=1):   # step 3
    income = plates * price                                  # step 4
    total += income
    print(rank, item, plates, "plates, Rs", income)
print("Total income: Rs", total)
```

```text
1 tea 90 plates, Rs 2700
2 samosa 60 plates, Rs 1500
3 momo 40 plates, Rs 6000
4 chowmein 25 plates, Rs 3000
Total income: Rs 13200
```

Tea sells the most plates, but momo earns the most money. Sorting by a different key (`s[1] * s[2]`, the income) would give a different ranking.
:::

::: try
Use the same `sales` list. Step 1: the key for income is `lambda s: s[1] * s[2]`. Write the `sorted()` call that gives the records from highest income to lowest, and write the order of the item names.
:::

::: misconception
"`key=lambda r: r[1]` changes the records into their marks." It is tempting because the key returns only the marks. But the key is used only to **compare**; `sorted()` still returns the full original tuples, in the new order.
:::

::: keyidea
Tuples compare element by element from the left; to sort records by any part, give `sorted()` a `key=lambda` that returns that part, and traverse the result with `for a, b in ...` unpacking.
:::

::: check
1. Is `("Ram", 50) < ("Ram", 45)` `True` or `False`? Explain.
2. Write a `sorted()` call that sorts `[("Om", 3.2), ("Uma", 3.8), ("Bal", 3.5)]` by GPA from highest to lowest.
3. What goes wrong in `for name, marks, roll in [("Sita", 78), ("Hari", 91)]:`?
:::

## 6.5 The Zip() function, The Inverse Zip(*) function
The class teacher has two lists from the same register: `names = ["Sita", "Hari", "Gita"]` and `marks = [78, 91, 65]`. You need pairs, like `("Sita", 78)`, to sort or print them together. Later, someone gives you a list of pairs and asks for the names alone and the marks alone. Is there a quick way in both directions?

::: definition
The **`zip()` function** takes two or more iterables and pairs up their elements by position: the first elements together, the second elements together, and so on. Each group is a tuple.

`zip()` returns a **zip object**, an *iterator*: an object that produces its results one at a time when a loop or a function like `list()` asks for them. An iterator can be used only once.
:::

In plain words: `zip` works like a zip on a jacket. It joins two sides tooth by tooth.

```mermaid
%% caption: Figure 6.5 — zip() joins, zip(*) separates
flowchart LR
  N["names: Sita, Hari"] --> Z["zip()"]
  M["marks: 78, 91"] --> Z
  Z --> P["(Sita, 78), (Hari, 91)"]
  P --> U["zip(*pairs)"]
  U --> N2["(Sita, Hari)"]
  U --> M2["(78, 91)"]
```

### Using zip()

```python
names = ["Sita", "Hari", "Gita"]
marks = [78, 91, 65]

z = zip(names, marks)
print(type(z))               # only a zip object, not the pairs
pairs = list(zip(names, marks))
print(pairs)                 # a list of tuples
print(dict(zip(names, marks)))   # a dictionary (topic 6.7)

for name, m in zip(names, marks):   # the most common use: loop over both
    print(name, m)
```

```text
<class 'zip'>
[('Sita', 78), ('Hari', 91), ('Gita', 65)]
{'Sita': 78, 'Hari': 91, 'Gita': 65}
Sita 78
Hari 91
Gita 65
```

The first `print` shows only the type, `zip`. If you print `z` itself, you see something like `<zip object at 0x7f...>` (a memory address that changes every run), not the pairs, because a zip object does not hold the pairs; it makes them when asked. To see the pairs, convert with `list()` or `tuple()`, or loop over it. `dict(zip(keys, values))` is a common way to build a dictionary, as topic 6.7 shows.

`zip()` can join more than two iterables:

```python
>>> list(zip(["Sita", "Hari"], [78, 91], ["A", "A+"]))
[('Sita', 78, 'A'), ('Hari', 91, 'A+')]
```

### Unequal lengths
If the iterables have different lengths, `zip()` **stops at the shortest** and silently drops the extra elements:

```python
>>> list(zip(["Sita", "Hari", "Gita"], [78, 91]))
[('Sita', 78), ('Hari', 91)]
```

Gita has no mark, so she disappears without any error. This can hide a mistake in your data. Since Python 3.10 (released in 2021), you can write `zip(a, b, strict=True)` to get an error instead:

```python
>>> list(zip(["Sita", "Hari", "Gita"], [78, 91], strict=True))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: zip() argument 2 is shorter than argument 1
```

### A zip object is used up after one pass

```python
>>> z = zip([1, 2], ["a", "b"])
>>> list(z)
[(1, 'a'), (2, 'b')]
>>> list(z)
[]
```

The second `list(z)` is empty, because the iterator already gave out all its pairs. If you need the pairs more than once, store `list(zip(...))` in a variable.

### The inverse zip: zip(*...)
First you need one new idea: the **star in a function call**.

::: definition
Writing `*` before a list or tuple **in a function call** unpacks it: each element becomes a separate argument. `f(*[a, b, c])` is the same as `f(a, b, c)`.

**Unzipping** (the **inverse zip**) means separating a list of pairs back into one group of first elements and one group of second elements. In Python it is written `zip(*pairs)`.
:::

```python
>>> nums = [3, 8, 5]
>>> print(nums)
[3, 8, 5]
>>> print(*nums)
3 8 5
```

`print(nums)` gets one argument, the list. `print(*nums)` gets three arguments, 3, 8 and 5, and prints them separated by spaces.

Now apply this to `zip`. If `pairs = [("Sita", 78), ("Hari", 91), ("Gita", 65)]`, then `zip(*pairs)` is the same as `zip(("Sita", 78), ("Hari", 91), ("Gita", 65))`. `zip` takes the first elements of all three tuples, then the second elements. The result is the names together and the marks together: the list has been unzipped.

```python
pairs = [("Sita", 78), ("Hari", 91), ("Gita", 65)]
names, marks = zip(*pairs)     # unzip, then unpack the two tuples
print(names)
print(marks)
print(list(names), max(marks))
```

```text
('Sita', 'Hari', 'Gita')
(78, 91, 65)
['Sita', 'Hari', 'Gita'] 91
```

Each result is a **tuple**. Use `list()` if you need lists. Zipping and then unzipping gives back the original groups.

::: {.example title="Marksheet from three lists"}
The exam section of a college has three lists in the same order: student names, Python marks and Maths marks. Print each student's total, then separate a sorted list of (name, total) pairs back into names and totals.

1. **Join** the three lists with `zip(names, python, maths)`; each step of the loop gives one student's `(name, p, m)`.
2. **Compute** `p + m` and collect `(name, total)` tuples in a list.
3. **Sort** the list by total, highest first, with `key=lambda r: r[1]` (topic 6.4).
4. **Unzip** with `zip(*ranked)` to get the names in rank order and the totals in rank order.

```python
names = ["Sita", "Hari", "Gita", "Anil"]
python = [78, 91, 65, 88]
maths = [85, 75, 90, 69]

totals = []
for name, p, m in zip(names, python, maths):     # step 1
    totals.append((name, p + m))                 # step 2
    print(name, p, m, p + m)

ranked = sorted(totals, key=lambda r: r[1], reverse=True)   # step 3
order, scores = zip(*ranked)                     # step 4
print("Rank order:", order)
print("Totals:", scores)
```

```text
Sita 78 85 163
Hari 91 75 166
Gita 65 90 155
Anil 88 69 157
Rank order: ('Hari', 'Sita', 'Anil', 'Gita')
Totals: (166, 163, 157, 155)
```
:::

::: try
`items = ["momo", "tea", "samosa"]` and `prices = [150, 30, 25, 60]`. Step 1: the lists have lengths 3 and 4, so `zip` will make 3 pairs. Write the value of `list(zip(items, prices))` and of `dict(zip(items, prices))`. Then, starting from `menu = [("momo", 150), ("tea", 30)]`, write one line that gives `food = ("momo", "tea")` and `cost = (150, 30)`.
:::

::: misconception
"`zip()` gives an error when the lists have different lengths." It is tempting because missing data feels like an error. In fact, `zip()` silently stops at the shortest iterable and drops the rest. Check the lengths yourself, or use `strict=True` (Python 3.10, released in 2021, and newer).
:::

::: keyidea
`zip(a, b)` pairs elements by position into tuples and stops at the shortest; `zip(*pairs)` does the reverse and splits pairs back into separate tuples.
:::

::: check
1. What does `list(zip("abc", [1, 2, 3, 4]))` give? Explain its length.
2. Explain in your own words why `zip(*pairs)` separates the pairs. What does the `*` do?
3. A student writes `z = zip(a, b)`, then `print(list(z))` twice. The second line prints `[]`. Why?
:::

## 6.6 Sets, Python Set Class, Set Operations
Thirty students signed up for the coding club on a paper form, but some signed twice. How many *different* students joined? And which students are in both the coding club and the football club? You could write loops and `if` checks, but Python has a type built for exactly these questions.

::: definition
A **set** is an unordered collection of **unique** elements. It is written in curly brackets, such as `{3, 1, 2}`.

- **Unordered** means the elements have no positions, so there is no index and no slicing.
- **Unique** means each value appears at most once; repeats are removed automatically.
- A set is **mutable**: you can add and remove elements.
:::

In plain words: a set is a bag of different things. It knows *what* is in it, not *in what order*.

### Creating a set

```python
odd = {1, 3, 5, 7}
print(odd)
nums = {3, 1, 3, 2, 1}          # repeats are removed
print(nums, len(nums))
from_list = set([4, 4, 2, 2, 2])   # set() from any iterable
print(from_list)
empty = set()                   # the ONLY way to make an empty set
print(empty, type(empty))
print(type({}))                 # {} is an empty DICTIONARY, not a set
```

```text
{1, 3, 5, 7}
{1, 2, 3} 3
{2, 4}
set() <class 'set'>
<class 'dict'>
```

Two important points:

1. **Empty set:** `{}` makes an empty *dictionary* (topic 6.7), because dictionaries also use curly brackets and they came first in Python. For an empty set, write `set()`.
2. **Order:** a set has no order. Python shows the elements in whatever order it stores them inside, which may differ from the order you typed. For a set of **strings**, the order shown can even change each time you run the program. If you need a fixed order for printing, use `sorted(s)`, which returns a sorted list.

```python
letters = set("banana")         # one element per different character
print(sorted(letters))          # sorted() gives a list in a fixed order
print(len(letters))
```

```text
['a', 'b', 'n']
3
```

If you print `letters` itself, you may see `{'n', 'a', 'b'}` on one run and `{'b', 'n', 'a'}` on another. Both are correct: it is the same set.

### What can go into a set: hashable values

You met **hashable** values in topic 6.1. Here is the idea in full.

::: definition
A value is **hashable** if Python can compute a fixed number from it, called its **hash**, that never changes while the value exists. Python uses the hash to find the value very quickly. Immutable built-in values (`int`, `float`, `str`, `bool`), and tuples whose elements are all hashable, are hashable. Mutable values (`list`, `set`, `dict`) are not, and neither is a tuple that contains one of them.
:::

Set elements must be hashable. A tuple is allowed; a list is not:

```python
>>> points = {(0, 0), (1, 2)}
>>> len(points)
2
>>> bad = {[1, 2], [3, 4]}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
>>> also_bad = {([1, 2], 3)}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

The second set fails too: its element is a tuple, but that tuple contains a list.

On Python 3.14 and newer, the message is longer, for example `TypeError: cannot use 'tuple' as a set element (unhashable type: 'list')`; the list inside the tuple is still the problem.

Why? If a list inside a set could change, its hash would change too, and Python could no longer find it. Because of hashing, the test `x in s` is very fast for a set, even with millions of elements, while `x in a_list` must check the elements one by one.

::: definition
An object is **subscriptable** if you can use square brackets `[ ]` after it to get an element, as in `t[0]` or `d["momo"]`.
:::

Because a set has no positions, it is not subscriptable, and indexing fails:

```python
>>> s = {10, 20, 30}
>>> s[0]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'set' object is not subscriptable
```

### The Python set class

::: definition
A **class** is the blueprint for a type of object: it defines what the objects can store and which methods they have. Every value in Python belongs to a class; `type(x)` tells you which.
:::

`set` is a built-in class. Every set you create is an object of this class, so it gets all the methods of the class. `type({1, 2})` shows `<class 'set'>`, and `help(set)` (Unit 1) lists the methods.

::: definition
A **KeyError** is the error Python raises when an element you ask to remove from a set, or a key you look up in a dictionary, is not there.
:::

The most used methods are:

| Method | What it does | If the element is missing |
|---|---|---|
| `s.add(x)` | adds one element `x` | (adds it) |
| `s.update(iterable)` | adds every element of the iterable | (adds them) |
| `s.remove(x)` | removes `x` | raises `KeyError` |
| `s.discard(x)` | removes `x` | does nothing, no error |
| `s.pop()` | removes and returns **some** element | `KeyError` if the set is empty |
| `s.clear()` | removes all elements | |
| `s.copy()` | returns a new set with the same elements | |


```python
s = {1, 2, 3}
s.add(4)
s.add(2)                 # already there: nothing changes
print(s)
s.update([5, 6, 5])      # adds 5 and 6
print(s)
s.discard(9)             # 9 is not there: no error
s.remove(1)
print(s)
x = s.pop()              # removes some element and returns it
print(x, s)
print(len(s), 3 in s, 1 in s)
```

```text
{1, 2, 3, 4}
{1, 2, 3, 4, 5, 6}
{2, 3, 4, 5, 6}
2 {3, 4, 5, 6}
4 True False
```

`pop()` removes and returns one element, and you cannot know in advance which one, because a set has no "last" element. With small integers it happened to return 2 here, but you must not rely on which element `pop()` returns.

The difference between `remove` and `discard` matters when the element might be missing:

```python
>>> s = {1, 2, 3}
>>> s.discard(9)
>>> s.remove(9)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 9
```

Use `remove` when a missing element means something is wrong and you want to know. Use `discard` when "remove it if it is there" is enough.

### Set operations
Sets are most powerful when you compare two of them. Python uses the same ideas as sets in mathematics.

::: definition
For two sets A and B:

- the **union** is the set of elements in A or B (or both);
- the **intersection** is the set of elements in both A and B;
- the **difference** A − B is the set of elements in A but not in B;
- the **symmetric difference** is the set of elements in exactly one of A and B.
:::

| Operation | Operator | Method | Result: elements that are... |
|---|---|---|---|
| Union | `A \| B` | `A.union(B)` | in A **or** B (or both) |
| Intersection | `A & B` | `A.intersection(B)` | in **both** A and B |
| Difference | `A - B` | `A.difference(B)` | in A but **not** in B |
| Symmetric difference | `A ^ B` | `A.symmetric_difference(B)` | in **exactly one** of them |

```mermaid
%% caption: Figure 6.6 — The three regions of two sets A and B
flowchart LR
  subgraph U["A | B: all three parts"]
    X["A - B<br/>only in A"]
    Y["A & B<br/>in both"]
    Z["B - A<br/>only in B"]
  end
```

Figure 6.6 shows that two sets split all elements into three regions. The union is all three. The intersection is the middle. `A - B` is the left part and `B - A` the right part. The symmetric difference `A ^ B` is the left and right parts together, without the middle.

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A | B)          # union
print(A & B)          # intersection
print(A - B)          # difference: in A, not in B
print(B - A)          # order matters for difference
print(A ^ B)          # symmetric difference
print(A.union(B) == A | B, A.intersection(B) == A & B)
```

```text
{1, 2, 3, 4, 5, 6}
{3, 4}
{1, 2}
{5, 6}
{1, 2, 5, 6}
True True
```

When the left side is a set, the operator forms need a set-like object on the right too: a set, a frozenset, or a dictionary key view (topic 6.7). A list is not allowed. The method forms accept any iterable, such as a list:

```python
>>> A = {1, 2}
>>> A.union([2, 3])
{1, 2, 3}
>>> A | [2, 3]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unsupported operand type(s) for |: 'set' and 'list'
```

None of these operations changes `A` or `B`; each returns a **new** set. (To change `A` in place, use `A |= B`, `A &= B`, and so on, or methods such as `A.update(B)`.)

::: {.interactive file="set-operations.html"}
Start with `A = {1, 2, 3, 4}` and `B = {3, 4, 5, 6}`, then remove 4 from `B`. Predict the new `A & B` and the new `A ^ B`. Change `B` on the page, try both operations, and see which region 4 moved to.
:::

### Subset, superset and disjoint sets

::: definition
A is a **subset** of B if every element of A is also in B. B is then a **superset** of A. Two sets are **disjoint** if they have no element in common.
:::

```python
>>> small = {1, 2}
>>> big = {1, 2, 3}
>>> small <= big, small.issubset(big)
(True, True)
>>> big >= small, big.issuperset(small)
(True, True)
>>> small < big          # proper subset: subset and not equal
True
>>> big < big
False
>>> {1, 2}.isdisjoint({3, 4})
True
```

Notice that `small <= big, small.issubset(big)` shows a tuple: two values separated by a comma make a tuple (topic 6.1).

### frozenset: a set that cannot change
A **frozenset** is an immutable set. It has the same operations as a set (`|`, `&`, `-`, `^`, `in`), but no `add`, `remove` or other changing methods. Because it is immutable, it is hashable, so it can be a dictionary key or an element of another set.

```python
>>> fs = frozenset([1, 2, 3])
>>> fs & {2, 3, 4}
frozenset({2, 3})
>>> fs.add(4)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'frozenset' object has no attribute 'add'
```

::: {.example title="Coding club and football club"}
The coding club and the football club each keep a list of roll numbers. The coding club's paper list has repeats. Find: how many different students joined coding; who is in both clubs; who is in at least one; who plays only football; and who is in exactly one club. Also check whether all members of the chess club are in the coding club.

1. **Remove repeats** with `set()`. A set keeps each roll number once.
2. **Both clubs** is the intersection `&`; **at least one** is the union `|`.
3. **Only football** is `football - coding`; **exactly one** is `coding ^ football`.
4. **All chess members in coding?** That is the subset test `chess <= coding`.
5. **Print with `sorted()`**, so the roll numbers appear in a fixed, readable order.

```python
coding_form = [3, 7, 12, 3, 15, 21, 7, 9]
football = {7, 9, 10, 18, 21}
chess = {3, 12}

coding = set(coding_form)                          # step 1
print("Coding members:", len(coding), "different students")
print("Both clubs:", sorted(coding & football))   # step 2
print("At least one:", sorted(coding | football))
print("Only football:", sorted(football - coding))   # step 3
print("Exactly one:", sorted(coding ^ football))
print("Chess inside coding?", chess <= coding)        # step 4
```

```text
Coding members: 6 different students
Both clubs: [7, 9, 21]
At least one: [3, 7, 9, 10, 12, 15, 18, 21]
Only football: [10, 18]
Exactly one: [3, 10, 12, 15, 18]
Chess inside coding? True
```

The form had 8 entries, but only 6 different students. Check the "exactly one" line: it equals "only coding" `{3, 12, 15}` plus "only football" `{10, 18}`.
:::

::: try
`bca = {"Sita", "Hari", "Gita", "Ram"}` are BCA students in the library today, and `bit = {"Ram", "Anil", "Gita"}` are BIT students there. Step 1: the names in both sets are Gita and Ram, so `bca & bit` has 2 elements. Now write `sorted()` of: `bca | bit`, `bca - bit`, `bit - bca` and `bca ^ bit`. (Remember that printing the set itself may show a different order each run.)
:::

::: misconception
"`s = {}` makes an empty set." It is tempting because sets use curly brackets. But `{}` is an empty **dictionary**: `type({})` is `<class 'dict'>`, and `s.add(1)` then fails with an `AttributeError`. Always write `set()` for an empty set.
:::

::: misconception
"A set keeps the order I typed, so I can use `s[0]` to get the first element." A set has no order and no index; `s[0]` is a `TypeError`. If you need order or positions, use a list or a tuple, or `sorted(s)` to make a sorted list.
:::

::: keyidea
A set holds unique, hashable values with no order; use it to remove repeats, test membership quickly, and answer "both / either / only / exactly one" questions with `&`, `|`, `-` and `^`.
:::

::: check
1. Why does `{[1, 2], [3]}` give an error but `{(1, 2), (3,)}` does not?
2. You want to remove "Hari" from a set of names, and it does not matter if he is already gone. Which method do you use, and why not the other?
3. `A = {1, 2, 3}`, `B = {2, 3, 4}`. Write `A | B`, `A & B`, `A - B` and `A ^ B`. Is `A ^ B` equal to `(A | B) - (A & B)`? Explain.
:::

## 6.7 Dictionaries — Creating a dictionary, Comparing two Dictionaries, Methods of dictionary Class, Traversing dictionaries, Nested dictionaries, Traversing Nested Dictionaries
A momo shop's menu has 30 items with prices. A customer asks, "How much is buff chilli?" With a list of (item, price) tuples, your program must check every tuple until it finds the name. A printed menu does better: you look up the *name* and read the *price*. Python's dictionary works the same way.

::: definition
A **dictionary** (type `dict`) is a mutable collection of **key: value** pairs, written in curly brackets, such as `{"momo": 150, "tea": 30}`.

- A **key** is the name you look up. Keys are unique in a dictionary and must be hashable (topic 6.6).
- A **value** is the data stored for that key. Values can be of any type and may repeat.
- One key with its value is called an **item** (or **entry**).
:::

In plain words: a dictionary is a lookup table. You give it a key, and it gives you the value.

```mermaid
%% caption: Figure 6.7 — A dictionary maps keys to values
flowchart LR
  K1["'momo'"] --> V1["150"]
  K2["'chowmein'"] --> V2["120"]
  K3["'tea'"] --> V3["30"]
```

### Creating a dictionary
There are several ways. All of the following build dictionaries:

```python
menu = {"momo": 150, "chowmein": 120, "tea": 30}       # 1. literal
empty = {}                                              # 2. empty dict
student = dict(name="Sita", age=20, course="BCA")       # 3. keyword arguments
pairs = dict([("Pokhara", 200), ("Chitwan", 160)])      # 4. list of pairs
codes = dict(zip(["KTM", "PKR"], ["Kathmandu", "Pokhara"]))   # 5. zip (6.5)
zeros = dict.fromkeys(["Sita", "Hari"], 0)              # 6. same value for each key

print(menu)
print(empty, len(empty))
print(student)
print(pairs)
print(codes)
print(zeros)
```

```text
{'momo': 150, 'chowmein': 120, 'tea': 30}
{} 0
{'name': 'Sita', 'age': 20, 'course': 'BCA'}
{'Pokhara': 200, 'Chitwan': 160}
{'KTM': 'Kathmandu', 'PKR': 'Pokhara'}
{'Sita': 0, 'Hari': 0}
```

Rules for keys:

- **Keys are unique.** If you write the same key twice, the last value wins: `{"tea": 25, "tea": 30}` is `{'tea': 30}`.
- **Keys must be hashable**: numbers, strings, and tuples whose elements are all hashable (numbers, strings, or tuples of these) are fine; lists, and tuples that contain a list, are not.
- **Values can be anything**, including lists and other dictionaries.

```python
>>> seats = {(1, "A"): "Sita", (1, "B"): "Hari"}    # tuple keys: row and seat
>>> seats[(1, "B")]
'Hari'
>>> bad = {["Sita"]: 78}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

::: definition
**Insertion order** is the order in which keys were first added to a dictionary. Since Python 3.7 (released in 2018), a dictionary is guaranteed to remember it.
:::

**Order of items.** Because a dictionary keeps insertion order, printing and looping follow that order. Updating the value of an existing key does not move it.

### Accessing values: [ ] versus get()

```python
>>> menu = {"momo": 150, "chowmein": 120, "tea": 30}
>>> menu["momo"]
150
>>> menu["pizza"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'pizza'
>>> print(menu.get("pizza"))
None
>>> menu.get("pizza", 0)
0
>>> "tea" in menu, 30 in menu
(True, False)
```

- `d[key]` returns the value, or raises a **KeyError** if the key is missing.
- `d.get(key)` returns the value, or `None` if the key is missing. `d.get(key, default)` returns `default` instead of `None`.
- `key in d` checks the **keys**, not the values. That is why `30 in menu` is `False`.

Use `[ ]` when the key must exist (a missing key is a bug you want to see). Use `get()` when a missing key is normal, as in counting (see below).

### Adding, updating and deleting

```python
menu = {"momo": 150, "chowmein": 120, "tea": 30}
menu["coffee"] = 80          # new key: adds an item at the end
menu["tea"] = 35             # existing key: updates the value
print(menu)
del menu["chowmein"]         # delete by key
print(menu)
print(len(menu))
```

```text
{'momo': 150, 'chowmein': 120, 'tea': 35, 'coffee': 80}
{'momo': 150, 'tea': 35, 'coffee': 80}
3
```

The same syntax `d[key] = value` both adds and updates: if the key exists, its value is replaced; if not, a new item is added. `del d[key]` raises a `KeyError` if the key is missing.

### Comparing two dictionaries
To compare dictionaries, you sometimes need only their keys. The method `d.keys()` gives them as a view.

::: definition
A **view** is a live window onto a dictionary's keys, values or items, returned by `keys()`, `values()` and `items()`. A view is not a copy: if the dictionary changes, the view shows the change.
:::

A **key view** (from `keys()`) behaves like a set of keys: it can be compared with `==`, and the set operators `-`, `&`, `|` and `^` work on it (topic 6.6).

Two dictionaries are **equal** (`==`) when they have exactly the same keys, each with the same value. **The order of the items does not matter.** This is different from lists, where order matters.

```python
shop_a = {"momo": 150, "tea": 30}
shop_b = {"tea": 30, "momo": 150}          # same items, different order
shop_c = {"momo": 160, "tea": 30}          # one price differs
print(shop_a == shop_b)
print(shop_a == shop_c, shop_a != shop_c)
print([1, 2] == [2, 1])                    # lists: order matters
print(shop_a.keys() == shop_c.keys())      # same keys?
```

```text
True
False True
False
True
```

The last line compares only the keys, using the key views of the two dictionaries.

Dictionaries cannot be compared with `<` or `>`, because there is no natural "smaller" dictionary:

```python
>>> {"a": 1} < {"a": 2}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

::: {.example title="Comparing two price lists"}
The canteen's old and new price lists are two dictionaries. Find out: are they the same? Which items are new? Which were removed? Which items changed price, and by how much?

1. **Same?** One `==` comparison answers it.
2. **New and removed items.** `d.keys()` behaves like a set of keys, so set difference works: `new.keys() - old.keys()` are the new items, and `old.keys() - new.keys()` are the removed ones.
3. **Common items** are `old.keys() & new.keys()`. For each common item (sorted, for a fixed order), compare the two prices.

```python
old = {"momo": 150, "tea": 30, "samosa": 25, "lassi": 70}
new = {"tea": 35, "momo": 150, "samosa": 30, "coffee": 80}

print("Same price list?", old == new)                  # step 1
print("New items:", sorted(new.keys() - old.keys()))   # step 2
print("Removed:", sorted(old.keys() - new.keys()))
for item in sorted(old.keys() & new.keys()):           # step 3
    if old[item] != new[item]:
        print(item, "changed by Rs", new[item] - old[item])
```

```text
Same price list? False
New items: ['coffee']
Removed: ['lassi']
samosa changed by Rs 5
tea changed by Rs 5
```

Momo is in both lists with the same price, so it is not printed.
:::

### Methods of the dictionary class
Like `set`, `dict` is a built-in class, and every dictionary has its methods. Remember that `keys()`, `values()` and `items()` return views (defined above).


| Method | What it does | Returns |
|---|---|---|
| `d.keys()` | all keys | a view of keys |
| `d.values()` | all values | a view of values |
| `d.items()` | all items | a view of `(key, value)` tuples |
| `d.get(k, default)` | value of `k`, or `default` (`None` if not given) | value |
| `d.update(other)` | adds or overwrites items from another dict (or pairs) | `None` |
| `d.pop(k, default)` | removes `k` and returns its value; `KeyError` if missing and no default | the value |
| `d.popitem()` | removes and returns the **last inserted** item | a `(key, value)` tuple |
| `d.setdefault(k, default)` | if `k` is missing, adds `k: default`; returns `d[k]` | value |
| `d.clear()` | removes all items | `None` |
| `d.copy()` | a new dictionary with the same items (a shallow copy) | dict |
| `dict.fromkeys(keys, v)` | a new dictionary, each key with value `v` | dict |

```python
marks = {"Sita": 78, "Hari": 91}
k = marks.keys()                     # a live view
print(k)
print(marks.values())
print(marks.items())
marks["Gita"] = 65
print(k)                             # the view shows the new key

marks.update({"Hari": 95, "Anil": 88})   # Hari updated, Anil added
print(marks)
print(marks.pop("Sita"))             # removes Sita, returns 78
print(marks.pop("Ram", "not found")) # missing key with default: no error
print(marks.popitem())               # removes the last inserted item
print(marks)
print(marks.setdefault("Hari", 0))   # exists: returns 95, no change
print(marks.setdefault("Om", 0))     # missing: adds Om: 0, returns 0
print(marks)

backup = marks.copy()
marks.clear()
print(marks, backup)
```

```text
dict_keys(['Sita', 'Hari'])
dict_values([78, 91])
dict_items([('Sita', 78), ('Hari', 91)])
dict_keys(['Sita', 'Hari', 'Gita'])
{'Sita': 78, 'Hari': 95, 'Gita': 65, 'Anil': 88}
78
not found
('Anil', 88)
{'Hari': 95, 'Gita': 65}
95
0
{'Hari': 95, 'Gita': 65, 'Om': 0}
{} {'Hari': 95, 'Gita': 65, 'Om': 0}
```

Read the output line by line against the table. Notice that `popitem()` removed Anil, the item added most recently, and that `backup` kept its items after `marks.clear()`, because `copy()` made a separate dictionary. In contrast, `backup = marks` would only make a second name for the **same** dictionary (aliasing, Unit 5, topic 5.8).

### Counting with a dictionary
A very common job is counting how often each thing appears. `get(key, 0)` makes this short: if the key is new, start from 0.

```python
votes = ["momo", "chowmein", "momo", "thukpa", "momo", "chowmein"]
count = {}
for v in votes:
    count[v] = count.get(v, 0) + 1
print(count)
```

```text
{'momo': 3, 'chowmein': 2, 'thukpa': 1}
```

Trace the first three votes: `count` starts empty. "momo": `get` returns 0, so `count["momo"]` becomes 1. "chowmein": becomes 1. "momo" again: `get` returns 1, so it becomes 2.

`setdefault()` is useful for **grouping**, where each value is a list:

```python
students = [("Sita", "BCA"), ("Hari", "BIT"), ("Gita", "BCA")]
groups = {}
for name, course in students:
    groups.setdefault(course, []).append(name)   # new course: start an empty list
print(groups)
```

```text
{'BCA': ['Sita', 'Gita'], 'BIT': ['Hari']}
```

### Traversing a dictionary
A `for` loop over a dictionary visits its **keys**, in insertion order. To get keys and values together, loop over `items()` and unpack each `(key, value)` tuple, as in topic 6.4.

```python
menu = {"momo": 150, "chowmein": 120, "tea": 30, "lassi": 70}

for item in menu:                    # keys only
    print(item, end=" ")
print()
for price in menu.values():          # values only
    print(price, end=" ")
print()
for item, price in menu.items():     # both: the usual way
    print(f"{item:10} Rs {price}")

print(sorted(menu))                  # keys in alphabetical order
cheap_first = sorted(menu.items(), key=lambda kv: kv[1])   # by value
print(cheap_first)
```

```text
momo chowmein tea lassi 
150 120 30 70 
momo       Rs 150
chowmein   Rs 120
tea        Rs 30
lassi      Rs 70
['chowmein', 'lassi', 'momo', 'tea']
[('tea', 30), ('lassi', 70), ('chowmein', 120), ('momo', 150)]
```

`end=" "` makes `print()` put a space instead of a new line after each value, and the empty `print()` ends the line. The f-string `f"{item:10}"` pads the item name to 10 characters so the prices line up. To sort a dictionary by value, sort its `items()` with a key that returns the value (`kv[1]`).

**Do not add or delete keys while looping over the dictionary itself.** Python stops with an error:

```python
>>> stock = {"momo": 0, "tea": 5, "samosa": 0}
>>> for item in stock:
...     if stock[item] == 0:
...         del stock[item]
...
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
RuntimeError: dictionary changed size during iteration
```

A **RuntimeError** is an error raised while the program is running that does not fit the other error types. Here it means that the dictionary changed size during the loop.

Loop over a copy of the keys instead: `for item in list(stock):`. Then deleting from `stock` is safe.

### Nested dictionaries

::: definition
A **nested dictionary** is a dictionary whose values are themselves dictionaries (or other collections). It stores records that have several fields, such as a student with a name, a course and marks.
:::

```mermaid
%% caption: Figure 6.8 — A nested dictionary of student records
flowchart LR
  R["students"] --> A["101"]
  R --> B["102"]
  A --> A1["name: 'Sita'"]
  A --> A2["marks"]
  A2 --> A3["Python: 78"]
  A2 --> A4["Maths: 85"]
  B --> B1["name: 'Hari'"]
  B --> B2["marks"]
```

Figure 6.8 shows the structure as a tree. The outer key is the roll number. Its value is an inner dictionary for one student. Inside it, `"marks"` holds a third dictionary, from subject to mark. To reach a value, chain the keys from the outside in:

```python
students = {
    101: {"name": "Sita", "course": "BCA", "marks": {"Python": 78, "Maths": 85}},
    102: {"name": "Hari", "course": "BIT", "marks": {"Python": 91, "Maths": 72}},
}
print(students[101]["name"])                 # outer key, then inner key
print(students[102]["marks"]["Python"])      # three levels
students[101]["marks"]["English"] = 80       # add a subject for Sita
students[103] = {"name": "Gita", "course": "BCA",
                 "marks": {"Python": 65, "Maths": 90}}   # add a student
print(len(students), students[101]["marks"])
```

```text
Sita
91
3 {'Python': 78, 'Maths': 85, 'English': 80}
```

Read `students[102]["marks"]["Python"]` from left to right: `students[102]` is Hari's dictionary; `["marks"]` is his marks dictionary; `["Python"]` is 91.

A nested dictionary also changes how `copy()` behaves.

::: definition
A **shallow copy** copies only the outer collection. Any inner collections (such as inner dictionaries) are not copied; the copy and the original share them.
:::

`copy()` makes a shallow copy: it copies the outer dictionary, but the inner dictionaries are shared. Changing an inner dictionary through the copy changes the original too:

```python
a = {"Sita": {"Python": 78}}
b = a.copy()
b["Sita"]["Python"] = 99      # changes the SHARED inner dictionary
print(a)
```

```text
{'Sita': {'Python': 99}}
```

(The `copy` module's `deepcopy()` copies every level. You will not need it in this course.)

### Traversing nested dictionaries
To visit every value in a nested dictionary, use **nested loops**: the outer loop goes over the outer items, and the inner loop goes over the inner dictionary of each.

::: {.example title="Student report from nested records"}
The exam section stores records as in Figure 6.8. Print, for each student, every subject mark, the total and the average (to 1 decimal place), and finally the top student.

1. **Outer loop:** `for roll, info in students.items()`. Each `info` is one student's dictionary.
2. **Inner loop:** `for subject, mark in info["marks"].items()`, printing each mark and adding it to a total.
3. **Average:** `total / len(info["marks"])`, so it works for any number of subjects.
4. **Top student:** keep the best average and the name seen so far, and update them when a higher average appears.

```python
students = {
    101: {"name": "Sita", "marks": {"Python": 78, "Maths": 85, "English": 80}},
    102: {"name": "Hari", "marks": {"Python": 91, "Maths": 72, "English": 68}},
    103: {"name": "Gita", "marks": {"Python": 65, "Maths": 90, "English": 88}},
}

best_name, best_avg = "", 0
for roll, info in students.items():                  # step 1
    print(roll, info["name"])
    total = 0
    for subject, mark in info["marks"].items():      # step 2
        print("  ", subject, mark)
        total += mark
    avg = round(total / len(info["marks"]), 1)       # step 3
    print("   Total:", total, "Average:", avg)
    if avg > best_avg:                               # step 4
        best_name, best_avg = info["name"], avg
print("Top student:", best_name, best_avg)
```

```text
101 Sita
   Python 78
   Maths 85
   English 80
   Total: 243 Average: 81.0
102 Hari
   Python 91
   Maths 72
   English 68
   Total: 231 Average: 77.0
103 Gita
   Python 65
   Maths 90
   English 88
   Total: 243 Average: 81.0
Top student: Sita 81.0
```

Check one line by hand: Gita's total is 65 + 90 + 88 = 243, and 243 / 3 = 81.0. Sita and Gita tie at 81.0. The test is `avg > best_avg` (strictly greater), so Gita does not replace Sita, and the first student found keeps the top place. With `>=`, Gita would win the tie.
:::

::: {.interactive file="nested-dictionary.html"}
Gita's average equals Sita's, but Sita is the top student. Predict the last line of the output if Gita's English mark is 89 instead of 88. Change it on the page and step through the program, watching where `info` points.
:::

::: try
Use the same `students` dictionary. Step 1: the outer loop is `for roll, info in students.items():`. Now write a program that prints, for every subject, the class average. Hint: first build a dictionary `subject_totals` with `subject_totals[subject] = subject_totals.get(subject, 0) + mark` in the inner loop, then divide each total by `len(students)`. Write the three averages it prints.
:::

### Choosing the right collection
You now know four collection types. The table compares them.

| Criterion | list | tuple | set | dict |
|---|---|---|---|---|
| Written as | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |
| Empty | `[]` or `list()` | `()` or `tuple()` | `set()` only | `{}` or `dict()` |
| Ordered? | yes, by index | yes, by index | no | keeps insertion order (3.7+), but no index |
| Mutable? | yes | no | yes (frozenset: no) | yes |
| Duplicates? | allowed | allowed | not allowed | keys unique, values may repeat |
| Access by | index `a[0]` | index `t[0]` | only `in` and loops | key `d["a"]` |
| Elements must be hashable? | no | no | yes | keys yes, values no |
| Typical use | a changing sequence (shopping cart) | a fixed record (GPS point, date) | unique values, membership, comparing groups | look up by name or ID (menu, phone book) |

```mermaid
%% caption: Figure 6.9 — Choosing a collection type
flowchart TD
  Q1{"Look up by key?"} -->|yes| D[dict]
  Q1 -->|no| Q2{"Only unique values?"}
  Q2 -->|"yes, order not needed"| S[set]
  Q2 -->|no| Q3{"Will it change?"}
  Q3 -->|yes| L[list]
  Q3 -->|no| T[tuple]
```

Figure 6.9 is a quick guide. For example, a phone book (find a number by name) is a dict; the roll numbers of students present today, with no repeats, are a set; a cart where items are added and removed is a list; and the 7 days of the week are a tuple.

::: misconception
"`dict.fromkeys(courses, [])` gives every course its own empty list." It is tempting because it looks like a list per key. But `fromkeys` uses the **same** value object for every key, so all keys share one list: appending for one course appends for all.

```python
groups = dict.fromkeys(["BCA", "BIT"], [])   # ONE list, shared by both keys
groups["BCA"].append("Sita")
print(groups)                                # Sita appears under BIT too

fixed = {}
for course in ["BCA", "BIT"]:
    fixed.setdefault(course, [])             # a NEW empty list for each key
fixed["BCA"].append("Sita")
print(fixed)
```

```text
{'BCA': ['Sita'], 'BIT': ['Sita']}
{'BCA': ['Sita'], 'BIT': []}
```

Use a loop with `setdefault(key, [])` (or `d[key] = []`), which creates a new list for each key.
:::

::: misconception
"`x in d` checks whether `x` is one of the values." It is tempting because the values are the data you care about. But `in` on a dictionary checks only the **keys**. To search values, write `x in d.values()`.
:::

::: misconception
"Two dictionaries with the same items in a different order are not equal." It is tempting because order matters for lists. For dictionaries, `==` compares only keys and values, so `{"a": 1, "b": 2} == {"b": 2, "a": 1}` is `True`.
:::

::: keyidea
A dictionary maps unique, hashable keys to values; use `d[k]` when the key must exist and `get()` when it may not, loop with `items()`, and nest dictionaries to store records.
:::

::: check
1. Explain the difference between `menu["pizza"]` and `menu.get("pizza", 0)` when `"pizza"` is not a key.
2. What is printed? `d = {"x": 1}; d.update({"x": 5, "y": 2}); print(d.popitem(), d)`
3. Which collection would you choose for (a) the roll numbers of students absent today, (b) each district's population, (c) the three angles of a triangle? Justify each.
4. Write the expression that gives Sita's Maths mark from the `students` dictionary in the student report example.
:::

## Connections
This unit built directly on Unit 5. Tuples are indexed and sliced exactly like lists, `sorted()` with a `lambda` key now sorts records, and functions that `return a, b` were packing tuples all along. The `for` loop from Unit 4 now traverses lists of tuples, set elements and dictionary items, and `if` statements decide what to count or report. Hashing explains why numbers and strings (immutable types from Unit 2), and tuples whose elements are all hashable, can be keys, while lists, and tuples that contain lists, cannot.

In Unit 7 (Files) you will save data to files and read it back. A line read from a file is a string, and you will often split it and store its parts in a tuple, a list or a dictionary, for example reading a marks file into a nested dictionary of students. In industry, dictionaries are everywhere: data sent between web apps (in a format called JSON) looks almost exactly like a nested Python dictionary, and sets are used to find duplicate records or compare two lists of customers.

## Summary
- A tuple is an ordered, immutable collection; commas make it, so a one-element tuple needs a trailing comma: `(5,)`.
- Packing puts values into a tuple (`t = 1, 2`), and unpacking takes them out (`a, b = t`); the counts must match, or Python raises `ValueError`.
- Changing a tuple element gives `TypeError: 'tuple' object does not support item assignment`; build a new tuple instead.
- `tuple()` converts any iterable to a tuple; `len`, `max`, `min`, `sum`, `sorted`, `count`, `index` and `in` read tuples, and `sorted()` returns a list.
- Indexing and slicing work as for lists; a slice is a new tuple, and you cannot assign to an index or slice.
- Tuples compare element by element from the left; sort a list of tuples by any field with `sorted(data, key=lambda r: r[i])`, and traverse it with `for a, b in data`.
- `zip()` pairs elements by position and stops at the shortest iterable; `zip(*pairs)` unzips pairs back into separate tuples.
- A set stores unique, hashable elements with no order; create an empty set with `set()`, because `{}` is an empty dictionary.
- `remove()` raises `KeyError` for a missing element and `discard()` does not; `|`, `&`, `-` and `^` give union, intersection, difference and symmetric difference.
- A dictionary maps unique, hashable keys to values, keeps insertion order (Python 3.7+), and compares equal when the same keys have the same values, in any order.
- `d[k]` raises `KeyError` for a missing key while `d.get(k, default)` does not; `items()` with unpacking is the usual way to traverse, and nested loops traverse nested dictionaries.

## Key terms
| Term | Meaning |
|---|---|
| Tuple | an ordered collection that cannot be changed after it is created |
| Element (item) | one value inside a collection |
| Packing | putting several values into one tuple, e.g. `t = 1, 2` |
| Unpacking | taking a tuple's elements into separate variables, e.g. `a, b = t` |
| Extended unpacking | unpacking with a starred variable that collects the rest into a list |
| Iterable | an object whose elements can be visited one by one, such as a list, string or range |
| `tuple()` function | builds a new tuple from an iterable |
| Method | a function that belongs to an object, called with a dot |
| Index | the position number of an element, starting at 0; negative indices count from the end |
| Slice | `t[start:stop:step]`, a new collection of elements from `start` up to but not including `stop` |
| Sorting | arranging elements in increasing or decreasing order |
| Traversing | visiting each element of a collection once, usually with a `for` loop |
| Key function | a function given to `sorted()` with `key=`, whose results decide the order |
| Stable sort | a sort that keeps equal elements in their original order |
| `zip()` | pairs the elements of several iterables by position into tuples |
| Iterator | an object that produces its values one at a time and can be used only once |
| Star in a call | `f(*seq)` passes each element of `seq` as a separate argument |
| Unzipping (inverse zip) | `zip(*pairs)`, which separates a list of pairs into separate tuples |
| Set | an unordered, mutable collection of unique, hashable elements |
| Hashable | having a fixed hash number, so it can be a set element or dictionary key |
| Subscriptable | able to use `[ ]` to get an element |
| Class | the blueprint for a type of object, defining its data and methods |
| KeyError | the error raised when a key or set element being looked up is missing |
| Union, intersection | elements in either set; elements in both sets |
| Difference, symmetric difference | elements in the first set only; elements in exactly one set |
| Subset, superset | A is a subset of B if all of A is in B; B is then a superset of A |
| Disjoint | having no element in common |
| frozenset | an immutable, hashable set |
| Dictionary (dict) | a mutable collection of unique key: value pairs |
| Key, value, item | the name looked up; the data stored for it; one key with its value |
| Insertion order | the order in which keys were first added, which dictionaries keep since Python 3.7 |
| View | a live window onto a dictionary's keys, values or items |
| Shallow copy | a copy of the outer collection only; inner collections are shared |
| Nested dictionary | a dictionary whose values are dictionaries |

## Practice questions

### Short answer
**Q1.** What is a tuple? How do you create a tuple with only one element? *[2 marks · Remember]*

**Q2.** Differentiate between the `remove()` and `discard()` methods of a set with an example. *[2 marks · Understand]*

**Q3.** Write the output of `list(zip([1, 2, 3], "ab"))` and explain it. *[2 marks · Apply]*

**Q4.** Why can a tuple be a dictionary key but a list cannot? *[2 marks · Understand]*

**Q5.** Given `t = (10, 20, 30, 40, 50)`, write the output of `t[1:4]`, `t[::-1]`, `t[-2]` and `t.index(40)`. *[2 marks · Apply]*

**Q6.** What is the difference between `d["k"]` and `d.get("k")` when the key `"k"` is missing? *[2 marks · Understand]*

**Q7.** Predict the output and explain it: *[2 marks · Apply]*

```python
s = {}
print(type(s))
a = {1, 2, 2, 3}
print(len(a))
```

### Medium answer
**Q8.** Explain the set operations union, intersection, difference and symmetric difference with an example of each, using both operators and methods. *[5 marks · Understand]*

**Q9.** Explain any five methods of the dictionary class with examples. *[5 marks · Apply]*

**Q10.** Write a program that stores five students as (name, marks) tuples in a list, prints them sorted from the highest marks to the lowest with a rank number, and prints the names of the students who scored 60 or more using `filter()` and a lambda. *[5 marks · Apply]* *(links Unit 5)*

**Q11.** Explain the `zip()` function and the inverse zip with examples. What happens when the iterables have different lengths? *[5 marks · Understand]*

**Q12.** Compare list, tuple, set and dictionary under at least five headings. *[5 marks · Analyse]*

### Long answer
**Q13.** What is a nested dictionary? Write a program that stores three students in a nested dictionary (roll number → name and a dictionary of three subject marks), adds a fourth student, and traverses it with nested loops to print each student's total, percentage and division using `if`-`elif`-`else`: Distinction (80% or more), First (60% or more), Second (45% or more), Pass (40% or more), otherwise Fail. *[10 marks · Create]* *(links Unit 4)*

**Q14.** What is a tuple? Explain how to create tuples, packing and unpacking, immutability, the `tuple()` function, the built-in functions and methods for tuples, and indexing and slicing, with examples. *[10 marks · Understand]*

### Application
**Q15.** A momo shop in Patan records each order as a (customer, item, plates) tuple. One evening's orders are: `orders = [("Sita", "momo", 2), ("Hari", "chowmein", 1), ("Sita", "tea", 3), ("Gita", "momo", 1), ("Hari", "momo", 3)]`, and the prices are `menu = {"momo": 150, "chowmein": 120, "tea": 30}`. The owner wants: (a) the number of different customers; (b) the total plates of each item; (c) a function `bill(customer)` that returns that customer's total in Rs; (d) all customers' bills from highest to lowest. Choose a suitable collection for each part, justify your choices, write the code and show the output. *[10 marks · Evaluate]* *(links Unit 5)*

## Answers

### Before you start
1. `marks[1:3]` is `[72, 90]` (indices 1 and 2; 3 is not included). `marks[-1]` is `64`, the last element.
2. It prints `8` and then `10` on separate lines. For the odd numbers 3 and 5, `n % 2 == 1` is true, so `continue` skips the `print`.
3. `['Om', 'Sita', 'Hari']`. The key is the length: "Om" has 2 letters, "Sita" and "Hari" both have 4. When keys are equal, `sorted()` keeps the original order, and "Sita" came before "Hari" in the list.

### 6.1 Creating Tuples
1. `(7)` is not a tuple; it is the integer 7, because brackets only group. `(7,)` is a one-element tuple, because of the comma. `7, 8` is a tuple of two elements: commas make a tuple even without brackets. `()` is the empty tuple. `[7]` is a list, not a tuple.
2. Python first evaluates the right side, `b, a`, and packs the two current values into a temporary tuple. Then it unpacks that tuple into the names on the left: `a` gets the old value of `b`, and `b` gets the old value of `a`. Because the values were packed before any assignment, nothing is lost.
3. Python raises `TypeError: 'tuple' object does not support item assignment`, because tuples are immutable. To store the corrected date, create a new tuple and assign it to the name: `dob = (2006, 6, 14)` (or `dob = dob[:1] + (6,) + dob[2:]`).
4. The tuple itself never changes: its elements cannot be replaced, so `t[0] = [5]` is a `TypeError`. But `t[0]` is a list, which is mutable, so `t[0].append(3)` works and `t` becomes `([1, 3], 2)`. The tuple still holds the same list; only the list's contents changed. Because it contains a list, `t` is not hashable and cannot be a dictionary key.

**Your turn:** `len(price_list)` is `2`. `price_list[1]` is `('coffee', 80)`. `item, price = price_list[0]` unpacks `('tea', 30)`, so `item` is `'tea'` and `price` is `30`.

### 6.2 tuple() function, Inbuilt functions for tuples
1. `tuple("abc")` is `('a', 'b', 'c')`, because a string is an iterable and each character becomes one element. `tuple(3)` raises `TypeError: 'int' object is not iterable`, because an integer is a single value that cannot be looped over.
2. Most list methods (`append`, `insert`, `remove`, `pop`, `sort`, `reverse`, `clear`) change the list. A tuple is immutable, so it cannot have methods that change it. Only the two read-only methods, `count()` and `index()`, remain.
3. `t.count(5)` is `2`; `t.index(5)` is `0` (the first 5); `sorted(t)` is `[1, 3, 5, 5]`; `type(sorted(t))` is `<class 'list'>`.

**Your turn:** The average is 353 / 5 = `70.6`. The first 78 is at index `1` (`scores.index(78)`). `scores.count(78)` is `2`. `tuple(sorted(scores))` is `(45, 60, 78, 78, 92)`.

### 6.3 Indexing and Slicing
1. `t[1]` is `'b'`; `t[-2]` is `'d'`; `t[1:4]` is `('b', 'c', 'd')`; `t[::2]` is `('a', 'c', 'e')`; `t[3:3]` is `()`, an empty tuple, because start equals stop.
2. `t[4]` is the single element at index 4 (for a tuple of strings, a string). `t[4:5]` is a slice, so it is always a new tuple, here containing that one element, such as `('e',)`.
3. Indexing must point to an existing element, so an index past the end raises `IndexError`. Slicing is defined to return "whatever elements exist in that range"; if none exist, it returns an empty tuple instead of an error.

**Your turn:** (a) `fees[3]` is `18000`. (b) `fees[2:5]` is `(15000, 18000, 20000)`. (c) `fees[-2:]` is `(20000, 22000)`. (d) `fees[::2]` is `(12000, 15000, 20000)`.

### 6.4 Sort tuples, Traverse Tuples from a list
1. `False`. The first elements are equal ("Ram" and "Ram"), so the second elements decide: 50 < 45 is false.
2. `sorted([("Om", 3.2), ("Uma", 3.8), ("Bal", 3.5)], key=lambda r: r[1], reverse=True)`, which gives `[('Uma', 3.8), ('Bal', 3.5), ('Om', 3.2)]`.
3. Each tuple has only 2 elements, but the `for` line tries to unpack 3 (`name, marks, roll`). Python raises `ValueError: not enough values to unpack (expected 3, got 2)` on the first iteration.

**Your turn:** `sorted(sales, key=lambda s: s[1] * s[2], reverse=True)`. The incomes are momo 6000, chowmein 3000, tea 2700 and samosa 1500, so the order is momo, chowmein, tea, samosa.

### 6.5 The Zip() function, The Inverse Zip(*) function
1. `[('a', 1), ('b', 2), ('c', 3)]`. A string is an iterable of characters, so `"abc"` gives 3 elements. `zip()` stops at the shortest iterable, so the 4 is dropped and there are 3 pairs.
2. `*pairs` in the call passes each pair as a separate argument, so `zip(*[("Sita", 78), ("Hari", 91)])` becomes `zip(("Sita", 78), ("Hari", 91))`. `zip` then takes the first element of every argument (`"Sita", "Hari"`) as one tuple, and the second elements (`78, 91`) as another. So the names and the marks come out separately.
3. A zip object is an iterator: it produces its pairs only once. The first `list(z)` uses up all the pairs, so the second `list(z)` finds nothing left and gives `[]`. Store the result of `list(zip(a, b))` if you need it twice.

**Your turn:** `list(zip(items, prices))` is `[('momo', 150), ('tea', 30), ('samosa', 25)]` (the 60 is dropped). `dict(zip(items, prices))` is `{'momo': 150, 'tea': 30, 'samosa': 25}`. The line is `food, cost = zip(*menu)`.

### 6.6 Sets, Python Set Class, Set Operations
1. Set elements must be hashable. Lists are mutable, so they are not hashable, and Python raises `TypeError: unhashable type: 'list'`. Tuples (of hashable values) are immutable and hashable, so they are allowed.
2. `discard("Hari")`, because it removes "Hari" if he is present and does nothing if he is not. `remove("Hari")` would raise a `KeyError` if he had already gone.
3. `A | B` is `{1, 2, 3, 4}`; `A & B` is `{2, 3}`; `A - B` is `{1}`; `A ^ B` is `{1, 4}`. Yes: `(A | B) - (A & B)` is `{1, 2, 3, 4} - {2, 3}`, which is `{1, 4}`. The symmetric difference is "in either set, but not in both", which is exactly the union minus the intersection.

**Your turn:** `sorted(bca | bit)` is `['Anil', 'Gita', 'Hari', 'Ram', 'Sita']`. `sorted(bca - bit)` is `['Hari', 'Sita']`. `sorted(bit - bca)` is `['Anil']`. `sorted(bca ^ bit)` is `['Anil', 'Hari', 'Sita']`.

### 6.7 Dictionaries — Creating a dictionary, Comparing two Dictionaries, Methods of dictionary Class, Traversing dictionaries, Nested dictionaries, Traversing Nested Dictionaries
1. `menu["pizza"]` raises `KeyError: 'pizza'` and stops the program (unless the error is caught). `menu.get("pizza", 0)` returns the default `0` and the program continues.
2. It prints `('y', 2) {'x': 5}`. `update` changes x to 5 and adds y at the end; `popitem()` removes and returns the last inserted item, `('y', 2)`, leaving `{'x': 5}`.
3. (a) A set: roll numbers are unique, order does not matter, and you will test "is roll 23 absent?" with `in`. (b) A dict, with district names as keys and populations as values, so you can look up a district by name. (c) A tuple: a triangle always has exactly three angles, the record should not change, and their order matches the vertices.
4. `students[101]["marks"]["Maths"]`, which is `85`.

**Your turn:**

```python
students = {
    101: {"name": "Sita", "marks": {"Python": 78, "Maths": 85, "English": 80}},
    102: {"name": "Hari", "marks": {"Python": 91, "Maths": 72, "English": 68}},
    103: {"name": "Gita", "marks": {"Python": 65, "Maths": 90, "English": 88}},
}
subject_totals = {}
for roll, info in students.items():
    for subject, mark in info["marks"].items():
        subject_totals[subject] = subject_totals.get(subject, 0) + mark
for subject, total in subject_totals.items():
    print(subject, round(total / len(students), 1))
```

```text
Python 78.0
Maths 82.3
English 78.7
```

### Practice questions
**Q1.** A tuple is an ordered collection of values that cannot be changed after it is created (it is immutable), written with commas and usually round brackets, e.g. `(27.7, 85.3)`. For one element, put a comma after it: `t = (5,)`. Without the comma, `(5)` is just the integer 5.

**Q2.** Both remove an element from a set. `remove(x)` raises a `KeyError` if `x` is not in the set; `discard(x)` does nothing in that case. Example: with `s = {1, 2}`, `s.discard(9)` is fine, but `s.remove(9)` gives `KeyError: 9`.

**Q3.** Output: `[(1, 'a'), (2, 'b')]`. `zip()` pairs elements by position into tuples. The string `"ab"` has only 2 characters, and `zip()` stops at the shortest iterable, so the 3 is dropped.

**Q4.** Dictionary keys must be hashable: Python stores each key by a fixed hash number. A tuple whose elements are all hashable (numbers, strings, or tuples of these) is immutable, so its hash never changes. (A tuple that contains a list is not hashable either.) A list is mutable; if it changed after being stored, its hash would change and Python could not find it, so lists are not allowed (`TypeError: unhashable type: 'list'`).

**Q5.** `t[1:4]` is `(20, 30, 40)`; `t[::-1]` is `(50, 40, 30, 20, 10)`; `t[-2]` is `40`; `t.index(40)` is `3`.

**Q6.** `d["k"]` raises a `KeyError` and stops the program. `d.get("k")` returns `None` without an error, and `d.get("k", default)` returns the given default. Use `get()` when a missing key is normal.

**Q7.** Output:

```python
s = {}
print(type(s))
a = {1, 2, 2, 3}
print(len(a))
```

```text
<class 'dict'>
3
```

`{}` makes an empty dictionary, not an empty set (use `set()` for that). A set keeps only unique elements, so the repeated 2 is stored once and `a` has 3 elements.

**Q8.** Marking points:

- Definition of a set (unordered, unique elements) and the example sets (1)
- Union `|` / `union()`: elements in either set, with result (1)
- Intersection `&` / `intersection()`: elements in both, with result (1)
- Difference `-` / `difference()`: in the first but not the second; order matters (1)
- Symmetric difference `^` / `symmetric_difference()`: in exactly one set, with result; operators need set-like objects (sets, frozensets, key views) while methods accept any iterable (1)

Model answer: A set is an unordered collection of unique elements. Set operations compare two sets and return a new set; they do not change the original sets. Each operation has an operator form and a method form. Take `A = {1, 2, 3, 4}` and `B = {3, 4, 5, 6}`.

*Union* gives the elements that are in A or in B or in both. `A | B` and `A.union(B)` both give `{1, 2, 3, 4, 5, 6}`. Repeated elements appear once.

*Intersection* gives the elements that are in both sets. `A & B` and `A.intersection(B)` give `{3, 4}`.

*Difference* gives the elements that are in the first set but not in the second. `A - B` and `A.difference(B)` give `{1, 2}`. Order matters: `B - A` gives `{5, 6}`.

*Symmetric difference* gives the elements that are in exactly one of the sets, not in both. `A ^ B` and `A.symmetric_difference(B)` give `{1, 2, 5, 6}`. It equals the union minus the intersection.

The operator forms need a set-like object on the right (a set, a frozenset or a dictionary key view): `A | [5]` is a `TypeError`. The method forms accept any iterable, so `A.union([5, 6])` works. For example, if `coding` and `football` are sets of roll numbers, `coding & football` gives the students in both clubs, and `coding ^ football` gives those in exactly one club.

**Q9.** Marking points (1 mark per method correctly explained with an example, any five):

- `keys()`, `values()`, `items()`: views of keys, values, `(key, value)` pairs
- `get(k, default)`: value or default, no KeyError
- `update(other)`: add or overwrite items
- `pop(k)`: remove a key and return its value
- `popitem()`: remove and return the last inserted item
- `setdefault(k, v)`: add `k: v` if missing, return the value
- `copy()`, `clear()`, `fromkeys()`

Model answer: A dictionary is a collection of key: value pairs. `dict` is a built-in class, and every dictionary has its methods. Take `marks = {"Sita": 78, "Hari": 91}`.

1. `items()` returns a view of all `(key, value)` tuples: `marks.items()` gives `dict_items([('Sita', 78), ('Hari', 91)])`. It is used to traverse: `for name, m in marks.items(): print(name, m)`. Similarly, `keys()` gives the keys and `values()` the values.
2. `get(key, default)` returns the value for the key, or the default if the key is missing, without an error. `marks.get("Sita")` gives 78; `marks.get("Ram", 0)` gives 0, while `marks["Ram"]` would raise a `KeyError`.
3. `update(other)` adds the items of another dictionary, overwriting existing keys: `marks.update({"Hari": 95, "Gita": 65})` changes Hari to 95 and adds Gita.
4. `pop(key)` removes the key and returns its value: `marks.pop("Sita")` returns 78 and removes Sita. With a default, `marks.pop("Ram", None)` gives no error for a missing key.
5. `setdefault(key, default)` returns the value if the key exists; otherwise it adds `key: default` and returns the default. `marks.setdefault("Om", 0)` adds Om with 0. It is useful for grouping.

Other methods: `popitem()` removes and returns the last inserted item; `copy()` returns a new dictionary with the same items; `clear()` empties the dictionary; `dict.fromkeys(["a", "b"], 0)` builds `{'a': 0, 'b': 0}`.

**Q10.** Marking points:

- List of five (name, marks) tuples (1)
- `sorted()` with `key=lambda s: s[1]` and `reverse=True` (1)
- Traversal with `enumerate(..., start=1)` and unpacking (1)
- `filter()` with a lambda, converted with `list()`, then names extracted (1)
- Correct output (1)

Model answer: Each record is a tuple, because a (name, marks) pair should not change, and the records are kept in a list. `sorted()` with a lambda key that returns the marks sorts the records; `reverse=True` puts the highest first. `enumerate(..., start=1)` gives the rank, and unpacking in the `for` line names the parts. `filter()` keeps the records for which the lambda returns `True` (Unit 5).

```python
students = [("Sita", 78), ("Hari", 91), ("Gita", 55), ("Anil", 64), ("Om", 42)]

ranked = sorted(students, key=lambda s: s[1], reverse=True)
for rank, (name, marks) in enumerate(ranked, start=1):
    print(rank, name, marks)

passed = list(filter(lambda s: s[1] >= 60, students))
print("60 or more:", [name for name, marks in passed])
```

```text
1 Hari 91
2 Sita 78
3 Anil 64
4 Gita 55
5 Om 42
60 or more: ['Sita', 'Hari', 'Anil']
```

The last line uses a list comprehension (Unit 5, topic 5.7) to take only the names from the filtered tuples. The original `students` list is unchanged, because `sorted()` returns a new list.

**Q11.** Marking points:

- `zip()` pairs elements by position into tuples; returns a zip object (iterator) (1)
- Example with `list(zip(...))` and/or `dict(zip(...))`, with output (1)
- Unequal lengths: stops at the shortest, extra elements dropped silently; `strict=True` (Python 3.10+) raises `ValueError` (1)
- Inverse zip `zip(*pairs)`: the star unpacks the list into separate arguments (1)
- Example of unzipping with output (1)

Model answer: The `zip()` function takes two or more iterables and joins their elements by position: the first elements form one tuple, the second elements the next, and so on. It returns a zip object, an iterator that produces the tuples one at a time and can be used only once, so we convert it with `list()` or loop over it.

```python
>>> names = ["Sita", "Hari", "Gita"]
>>> marks = [78, 91, 65]
>>> list(zip(names, marks))
[('Sita', 78), ('Hari', 91), ('Gita', 65)]
>>> dict(zip(names, marks))
{'Sita': 78, 'Hari': 91, 'Gita': 65}
```

If the iterables have different lengths, `zip()` stops at the shortest one and silently drops the extra elements: `list(zip([1, 2, 3], "ab"))` gives `[(1, 'a'), (2, 'b')]`. Since Python 3.10 (released in 2021), `zip(a, b, strict=True)` raises a `ValueError` instead.

The inverse zip separates a list of pairs back into separate groups. A star before a list in a function call passes each element as a separate argument. So `zip(*pairs)` with `pairs = [("Sita", 78), ("Hari", 91)]` is `zip(("Sita", 78), ("Hari", 91))`, which collects the first elements and then the second elements:

```python
>>> pairs = [("Sita", 78), ("Hari", 91)]
>>> names, marks = zip(*pairs)
>>> names
('Sita', 'Hari')
>>> marks
(78, 91)
```

The results are tuples. Zipping and then unzipping gives back the original groups.

**Q12.** Marking points (1 mark per correctly compared heading, any five): syntax and empty form; order and indexing; mutability; duplicates; access method; hashability requirement; typical use.

Model answer:

| Heading | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Syntax | `[1, 2]`; empty `[]` | `(1, 2)`; empty `()`; one element `(1,)` | `{1, 2}`; empty only `set()` | `{"a": 1}`; empty `{}` |
| Order and indexing | ordered; index and slice | ordered; index and slice | no order; no index | keeps insertion order (Python 3.7+); access by key, not index |
| Mutability | mutable | immutable | mutable (frozenset is immutable) | mutable |
| Duplicates | allowed | allowed | not allowed | keys unique; values may repeat |
| Hashable elements needed? | no | no | yes | keys yes; values no |
| Typical use | a sequence that changes, such as a shopping cart | a fixed record, such as (latitude, longitude) | unique values and group comparisons, such as club members | lookup by key, such as a menu with prices |

In short, choose a dictionary when you look things up by a key; a set when only unique values and membership matter; a list when an ordered sequence must change; and a tuple when an ordered record must stay fixed.

**Q13.** Marking points:

- Definition of a nested dictionary, with the structure explained (1)
- Correct nested dictionary of three students with three subjects (1.5)
- Adding a fourth student correctly (1)
- Outer loop over `items()` and inner loop over the marks dictionary (2)
- Total and percentage computed correctly (1.5)
- `if`-`elif`-`else` division with the correct boundaries and order (2)
- Correct output (1)

Model answer: A nested dictionary is a dictionary whose values are themselves dictionaries. It suits records with several fields. Here, the outer key is the roll number. Its value is an inner dictionary with the student's name and a third dictionary that maps each subject to its mark (out of 100). A value is reached by chaining keys, such as `students[2]["marks"]["Maths"]`.

To traverse it, an outer `for` loop goes over `students.items()`, unpacking the roll number and the student's dictionary. An inner `for` loop goes over that student's marks dictionary and adds the marks. The percentage is the total divided by the maximum (100 per subject) times 100. The division is chosen with `if`-`elif`-`else` (Unit 4). The conditions are checked from the highest boundary down, so the first true condition gives the correct division.

```python
students = {
    1: {"name": "Sita", "marks": {"Python": 85, "Maths": 90, "English": 78}},
    2: {"name": "Hari", "marks": {"Python": 62, "Maths": 55, "English": 70}},
    3: {"name": "Gita", "marks": {"Python": 40, "Maths": 35, "English": 52}},
}
students[4] = {"name": "Anil", "marks": {"Python": 30, "Maths": 28, "English": 45}}

for roll, info in students.items():
    total = 0
    for subject, mark in info["marks"].items():
        total += mark
    percent = round(total / (100 * len(info["marks"])) * 100, 2)
    if percent >= 80:
        division = "Distinction"
    elif percent >= 60:
        division = "First"
    elif percent >= 45:
        division = "Second"
    elif percent >= 40:
        division = "Pass"
    else:
        division = "Fail"
    print(roll, info["name"], total, percent, division)
```

```text
1 Sita 253 84.33 Distinction
2 Hari 187 62.33 First
3 Gita 127 42.33 Pass
4 Anil 103 34.33 Fail
```

Check Sita: 85 + 90 + 78 = 253, and 253 / 300 × 100 = 84.33, which is at least 80, so Distinction. Gita's total is 127, which is 42.33%: not 45 or more, but at least 40, so Pass. Anil's 103 is 34.33%, so Fail. The order of the `elif` branches matters: if `percent >= 40` came first, Sita would wrongly get Pass. Because dictionaries keep insertion order, the students are printed in the order 1, 2, 3, 4.

**Q14.** Marking points:

- Definition: ordered, immutable collection; commas make it (1)
- Creation: brackets, without brackets, empty `()`, one element `(5,)` with the trap explained (1.5)
- Packing and unpacking, including swap and count mismatch `ValueError` (1.5)
- Immutability: `TypeError` on assignment, no `append`, building a new tuple; reasons to use tuples (1.5)
- `tuple()` from list, string, range; `TypeError` for an integer (1)
- Built-in functions `len`, `max`, `min`, `sum`, `sorted` (returns a list), `in`; methods `count`, `index` (2)
- Indexing (positive and negative, `IndexError`) and slicing (stop excluded, step, reverse, result is a tuple) (1.5)

Model answer: A tuple is an ordered collection of values that cannot be changed after it is created. Its elements can be of any type, such as `("Sita", 21, "BCA")`.

*Creating tuples.* A tuple is written as values separated by commas, usually in round brackets: `location = (27.706, 85.315)`. The commas make the tuple, so `days = "Sun", "Mon"` is also a tuple. `()` is the empty tuple. A one-element tuple needs a comma: `(5,)`. Without it, `(5)` is just the integer 5.

*Packing and unpacking.* `record = "Hari", 19, "BIT"` packs three values into one tuple. `name, age, course = record` unpacks it into three variables. The number of variables must equal the number of elements; otherwise Python raises a `ValueError`. Packing and unpacking together swap two values: `x, y = y, x`.

*Immutability.* A tuple is immutable. `location[0] = 28.0` raises `TypeError: 'tuple' object does not support item assignment`, and tuples have no `append`. To get a different tuple, build a new one, such as `location = location + (1400,)`. Immutability protects fixed data. A tuple whose elements are all hashable (numbers, strings, or tuples of these) is itself hashable, so it can be a dictionary key or a set element. A tuple that contains a list is not: its list can still change (`t[0].append(...)` works), so `{([1], 2): "x"}` is a `TypeError`.

*The tuple() function.* `tuple(iterable)` builds a new tuple from any iterable: `tuple([70, 85])` is `(70, 85)`, `tuple("abc")` is `('a', 'b', 'c')`, and `tuple(range(3))` is `(0, 1, 2)`. `tuple(5)` is a `TypeError`, because an integer is not iterable.

*Functions and methods.* For `temps = (18, 21, 24, 23, 19, 24, 20)`: `len(temps)` is 7, `max(temps)` is 24, `min(temps)` is 18, `sum(temps)` is 149, and `24 in temps` is `True`. `sorted(temps)` returns a new **list**, `[18, 19, 20, 21, 23, 24, 24]`. A tuple has only two methods, because it cannot change: `temps.count(24)` is 2, and `temps.index(24)` is 2, the index of the first 24. `index()` raises a `ValueError` if the value is missing.

*Indexing and slicing.* Indices start at 0; negative indices count from the end. For `t = (10, 20, 30, 40, 50)`, `t[0]` is 10 and `t[-1]` is 50; `t[5]` raises `IndexError`. A slice `t[start:stop:step]` gives a new tuple from `start` up to, but not including, `stop`: `t[1:4]` is `(20, 30, 40)`, `t[::2]` is `(10, 30, 50)` and `t[::-1]` is `(50, 40, 30, 20, 10)`. A slice out of range gives an empty tuple, not an error. Assigning to an index or slice is a `TypeError`.

**Q15.** Marking points:

- (a) a set of customers with a justified choice (unique values), correct count (2)
- (b) a dict from item to plates, built with `get()`, justified (lookup by item name) (2)
- (c) a function that loops over the orders, uses the `menu` dict to look up prices, and returns the total (2)
- (d) a dict of bills built by calling the function for each customer, sorted by value with a lambda (2)
- Correct output and overall evaluation of the choices (2)

Model answer: Each order is a tuple, because an order record (customer, item, plates) should not change after it is taken. The orders are kept in a list, because new orders are added during the evening.

(a) The number of different customers needs only unique values, and order does not matter, so a **set** is the right choice. A loop with `add()` collects the names, and repeats disappear.

(b) Totals per item are looked up by the item's name, so a **dictionary** from item to plates is right. `get(item, 0) + plates` starts each new item from 0.

(c) The function loops over all orders, unpacks each tuple, and for the given customer adds `plates * menu[item]`, looking up the price in the `menu` dictionary by key. A function (Unit 5) lets the owner reuse the calculation for any customer.

(d) A dictionary from customer to bill is built by calling `bill()` for each customer in the set. Sorting its `items()` with `key=lambda kv: kv[1]` and `reverse=True` gives the bills from highest to lowest. The customer set is sorted first, so the dictionary is built in a fixed order.

```python
orders = [("Sita", "momo", 2), ("Hari", "chowmein", 1), ("Sita", "tea", 3),
          ("Gita", "momo", 1), ("Hari", "momo", 3)]
menu = {"momo": 150, "chowmein": 120, "tea": 30}

# (a) different customers: a set
customers = set()
for customer, item, plates in orders:
    customers.add(customer)
print("Different customers:", len(customers))

# (b) plates of each item: a dictionary
item_plates = {}
for customer, item, plates in orders:
    item_plates[item] = item_plates.get(item, 0) + plates
print("Plates per item:", item_plates)

# (c) a function for one customer's bill
def bill(name):
    """Return the total bill in Rs for one customer."""
    total = 0
    for customer, item, plates in orders:
        if customer == name:
            total += plates * menu[item]
    return total

print("Sita's bill: Rs", bill("Sita"))

# (d) all bills, highest first
bills = {}
for c in sorted(customers):
    bills[c] = bill(c)
for name, amount in sorted(bills.items(), key=lambda kv: kv[1], reverse=True):
    print(name, "Rs", amount)
```

```text
Different customers: 3
Plates per item: {'momo': 6, 'chowmein': 1, 'tea': 3}
Sita's bill: Rs 390
Hari Rs 570
Sita Rs 390
Gita Rs 150
```

Check Hari: 1 chowmein × 120 + 3 momo × 150 = 120 + 450 = 570. Sita: 2 × 150 + 3 × 30 = 390. Gita: 150. Evaluation: each type matches the job. The set removed the repeated names (5 orders, 3 customers) without any `if` check. The dictionaries give the price of an item or the plates of an item directly by name, instead of searching a list. The tuples keep each order fixed. A list alone could store everything, but the code would need extra loops to remove repeats and to search for prices, so it would be longer and slower for a large menu.

## Further reading
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapters on sequences (lists and tuples) and on mapping and set types (dictionaries and sets).
- Allen Downey, *Think Python* (Green Tea Press): the chapters "Dictionaries" and "Tuples" (including tuple assignment, `zip` and comparing tuples).
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapter on lists and dictionaries, and the material on tuples and sets.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapters on tuples and sets, and on dictionaries.
- The official Python Tutorial at docs.python.org, section 5 "Data Structures" (5.3 Tuples and Sequences, 5.4 Sets, 5.5 Dictionaries, 5.6 Looping Techniques).
