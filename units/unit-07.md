# Unit 7: Files

## Learning objectives
By the end of this unit you will be able to:

1. Explain what a file is, and distinguish text files from binary files and relative paths from absolute paths. *(Understand)*
2. Open a file with the correct mode and encoding, write text with `write()`, `writelines()` and `print(..., file=f)`, and close it safely with `close()` or a `with` statement. *(Apply)*
3. Write numbers to a text file, one per line or separated by spaces or commas. *(Apply)*
4. Read numbers back with `read()`, `readline()`, `readlines()` or a `for` loop, convert them with `int()` or `float()`, and find their sum, average, maximum and minimum. *(Apply)*
5. Find and fix common file bugs, such as a blank line that breaks `int()` and a missing file that raises `FileNotFoundError`. *(Analyse)*
6. Choose between the modes `w`, `a` and `x` to overwrite, append to or safely create a file, and justify the choice. *(Evaluate)*
7. Move the file pointer with `seek()` and find it with `tell()`, and create small file programs such as a marks file, an expense log and a file copier. *(Apply, Create)*

## Before you start
This unit uses almost everything you have learnt so far:

- Strings, the escape sequence `\n`, `int()`, `float()`, `str()` and f-strings such as `f"{x:.2f}"` (Unit 2).
- `for` and `while` loops, `if`-`elif`-`else` and `continue` (Unit 4).
- Functions with `def`, parameters and `return`; lists, `append()`, `sum()`, `max()`, `min()`, `len()` and list comprehensions (Unit 5).
- Tuples and dictionaries, including `get()` and looping over `items()` (Unit 6).

::: check
1. (Unit 6) `prices = {"momo": 180}`. Write one line that adds `"tea"` with price `25`, and a loop that prints every item and its price.
2. (Unit 6) A tuple and a list both hold several values. Give one difference between them.
3. (Unit 5) Write a function `average(nums)` that returns the average of a list of numbers. What does `[str(n) for n in [4, 5]]` give?
:::

## The big picture
Hari runs a small momo shop in Patan. Every evening his Python program adds up the day's sales. It works well, but when he closes the program, every number disappears. The next morning he must type everything again. Why? Variables live in the computer's **main memory (RAM)**, which is emptied when a program ends or the power goes off.

To keep data, a program must save it in a **file** on a disk. Then the program can read it again tomorrow, next month or on another computer. Files are how your marks, bank statements, photos and app settings survive. In this unit you will open files, write text and numbers into them, read the numbers back, add new data at the end, and move around inside a file with `seek()`. It is the last unit of the course, so you will also use functions, lists and dictionaries from earlier units.

```mermaid
%% caption: Figure 7.1 — Concept map of Unit 7
mindmap
  root((Files))
    Open and close
      open and modes
      encoding utf-8
      with statement
    Write
      write and writelines
      print with file
      numbers with str
    Read
      read and readline
      readlines and for loop
      strip, split, int
    Append
      mode a
      expense log
    Move
      seek
      tell
```

## 7.1 Opening a file, Writing Text, Closing files
You type a long notice for the college computer lab, and your program prints it. Then the program ends, and the notice is gone. How can the program save the notice so that anyone can open it later in Notepad?

::: definition
A **file** is a named collection of data stored on a storage device, such as a hard disk, SSD or pen drive. The data stays there after the program ends and after the computer is switched off.

A **text file** stores characters (letters, digits, spaces, newlines) that you can read in a simple editor such as Notepad. Examples: `.txt`, `.py`, `.csv`.

A **binary file** stores raw bytes that only a suitable program understands. Examples: `.jpg` pictures, `.mp3` songs, `.pdf` and `.exe` files. A **byte** is a group of 8 bits (0s and 1s); it is the basic unit of file size.
:::

In plain words: a file is a box on the disk with a name. A text file holds readable characters; a binary file holds data that looks like rubbish in Notepad.

| Criterion | Text file | Binary file |
|---|---|---|
| Contains | characters in lines | raw bytes |
| Open in Notepad? | readable | unreadable symbols |
| Examples | `marks.txt`, `hello.py` | `photo.jpg`, `song.mp3` |
| Python mode letter | `t` (the default) | `b` |
| Python reads it as | `str` (text) | `bytes` |

This unit works mainly with text files. Binary files appear briefly in 7.4 and 7.5.

One difference between systems matters all through this unit. The end of a line is stored differently:

- **On Linux and macOS, a line ending takes 1 byte:** the newline character `\n`.
- **On Windows, a line ending takes 2 bytes:** `\r\n` (a "carriage return" and then the newline).

In text mode Python hides this. When you write `\n` on Windows, Python stores `\r\n`. When you read, Python turns `\r\n` back into `\n`. So your strings look the same on every system, but **file sizes and file positions are different** whenever the file contains a line ending (`\n`), even a file of one line. In these notes, a size or position that depends on the system is given for both: Linux/macOS first, then Windows.

### File paths and the current working directory

::: definition
A **path** is the address of a file: the folders you pass through to reach it, plus the file name.

An **absolute path** starts from the top of the disk, such as `C:\Users\Sita\python\marks.txt` on Windows or `/home/sita/python/marks.txt` on Linux.

A **relative path** starts from the current working directory, such as `marks.txt` or `data/marks.txt`.

The **current working directory** (CWD) is the folder your program is "standing in" while it runs. A relative path is searched for there.
:::

When you run `python marks.py` from a terminal, the CWD is usually the folder where you typed the command. In IDLE it is usually the folder that holds your script. In VS Code it is usually the folder you opened in VS Code, so open the folder that holds your script. To see it:

```python
# Find out which folder Python is working in
import os            # os: a standard module for working with the operating system
print(os.getcwd())   # shows something like C:\Users\Sita\python or /home/sita/python
```

In these notes, every file name is a relative path, so keep your `.py` script and its data files in the same folder.

Windows writes paths with backslashes `\`. But in a Python string, a backslash starts an escape sequence (Unit 2). So `"C:\new\notes.txt"` hides two newlines. The cure is a **raw string**: a string with the letter `r` before the opening quote. In a raw string, a backslash is just a backslash:

```python
>>> print("C:\new\notes.txt")
C:
ew
otes.txt
>>> print(r"C:\new\notes.txt")
C:\new\notes.txt
```

There are three safe ways to write a Windows path:

```python
# Three safe ways to write the same Windows path
path1 = "C:\\Users\\Sita\\marks.txt"    # double each backslash
path2 = r"C:\Users\Sita\marks.txt"      # raw string: backslashes stay as they are
path3 = "C:/Users/Sita/marks.txt"       # forward slashes also work on Windows
```

### Opening a file: open()

::: definition
**`open(file, mode, encoding=...)`** is a built-in function that connects your program to a file and returns a **file object**. A file object is the value you use to read from or write to that file.

The **mode** is a short string that says what you want to do with the file: read, write, append and so on.

The **file pointer** (also called the file position) is an invisible marker inside an open file. It shows where the next read or write will happen. Every read or write moves it forward.
:::

```python
f = open("notice.txt", "w", encoding="utf-8")
#  ^         ^          ^          ^
#  file      file       mode       how characters
#  object    name                  become bytes
```

The main modes are below. To **truncate** a file means to cut it short. Opening a file with `w` truncates it to nothing: it empties the file, and its old contents are deleted. **Create** means a new, empty file is made.

| Mode | Meaning | Read? | Write? | If the file exists | If the file does not exist | Pointer starts at |
|---|---|---|---|---|---|---|
| `r` | read (the default) | yes | no | opens it | `FileNotFoundError` | start |
| `w` | write | no | yes | **truncates** it | creates it | start |
| `a` | append | no | yes | keeps contents | creates it | end (every write goes to the end) |
| `x` | exclusive create | no | yes | `FileExistsError` | creates it | start |
| `r+` | read and write | yes | yes | keeps contents | `FileNotFoundError` | start |
| `w+` | write and read | yes | yes | **truncates** it | creates it | start |
| `a+` | append and read | yes | yes | keeps contents | creates it | end (every write goes to the end) |

Add `b` for a binary file: `rb`, `wb`, `ab`, `rb+` and so on. In binary mode you read and write `bytes`, not `str`, and you do not give an encoding. A plain mode such as `r` means `rt` (text).

`FileNotFoundError` and `FileExistsError` are error messages; you will learn to handle them in 7.3. The modes `w`, `w+` and `x` all create a missing file, but only `x` protects an existing one. You will see this below.

### The encoding argument

::: definition
An **encoding** is a rule that turns characters into bytes when writing, and bytes back into characters when reading.

**UTF-8** is the most common encoding today. It can store the characters of every language, using 1 to 4 bytes per character: English letters take 1 byte each, and Devanagari letters such as न take 3 bytes each.
:::

If you leave out `encoding`, Python uses your computer's default. On Linux and macOS this is UTF-8. On Windows, Python 3.14 and earlier use an older Windows encoding (usually cp1252) that cannot store Nepali text, so writing न gives a `UnicodeEncodeError`. Python 3.15 (October 2026) makes UTF-8 the default on every system. So a file written on one computer may show wrong characters on another. Always write `encoding="utf-8"` for text files: your program then behaves the same on every computer.

### Writing text: write(), writelines() and print(file=f)

::: definition
**`f.write(s)`** writes the string `s` to the file at the file pointer and **returns** the number of characters written. It does **not** add a newline.

**`f.writelines(list_of_strings)`** writes each string in the list, one after another. It also adds **no** newlines.

**`print(..., file=f)`** works like normal `print()`, but sends the text to the file `f` instead of the screen. It adds spaces between values and a newline at the end, as usual.
:::

```python
>>> f = open("notice.txt", "w", encoding="utf-8")
>>> f
<_io.TextIOWrapper name='notice.txt' mode='w' encoding='utf-8'>
>>> f.write("Lab closed on Saturday.\n")
24
>>> f.write("Bring your ID card.\n")
20
>>> f.close()
```

`f` shows that it is a text file object (`TextIOWrapper`) with its name, mode and encoding. Each `write()` shows a number: the shell displays the return value. "Lab closed on Saturday." has 23 characters, plus 1 for `\n`, so 24. In a script, nobody sees this number unless you print it.

Now `notice.txt` contains:

```text
Lab closed on Saturday.
Bring your ID card.
```

Without the `\n`, both sentences would be on one line: `Lab closed on Saturday.Bring your ID card.`

Now that `notice.txt` exists, mode `x` refuses to touch it, while `w` would have emptied it:

```python
>>> open("notice.txt", "x", encoding="utf-8")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
FileExistsError: [Errno 17] File exists: 'notice.txt'
```

(The tracebacks in this unit are from Python 3.12. Python 3.13 and newer also show the line of code, and the marks under a line look different, such as `~~~^^^`. As Unit 1 said, read the last line first; it is the same in every version.)

### Closing a file: close() and the buffer

::: definition
**`f.close()`** finishes your work with the file: it saves any waiting data to the disk and releases the file. After closing, the file object cannot be used.

A **buffer** is a small area of memory where Python collects written data before sending it to the disk in one go. Writing to the disk is slow, so collecting data first is faster.

**`f.flush()`** sends the data in the buffer to the disk now, without closing the file.
:::

```mermaid
%% caption: Figure 7.2 — Written data waits in a buffer
sequenceDiagram
  participant P as Your program
  participant B as Buffer (RAM)
  participant D as File on disk
  P->>B: f.write("Momo Rs 180")
  Note over B: data waits here
  P->>B: f.flush() or f.close()
  B->>D: data saved to disk
```

Watch the buffer at work. `os.path.getsize(name)` returns the size of a file on the disk, in bytes:

```python
>>> import os
>>> f = open("draft.txt", "w", encoding="utf-8")
>>> f.write("Momo Rs 180")
11
>>> os.path.getsize("draft.txt")
0
>>> f.flush()
>>> os.path.getsize("draft.txt")
11
>>> f.close()
```

After `write()`, the disk file is still empty (size 0): the 11 characters are waiting in the buffer. (We wrote no newline, so the size is the same on every system.) After `flush()`, they are on the disk. `close()` flushes too. So if your program crashes or the power fails before `close()`, the last writes may be lost. (The buffer's size depends on the Python version and is often thousands of bytes or more. When the buffer is full, Python sends it to the disk early, so you cannot rely on either behaviour.)

Closing matters for three reasons:

1. **Data is saved.** `close()` empties the buffer to the disk.
2. **Other programs can use the file.** On Windows, an open file may be locked, so you cannot delete or rename it.
3. **Resources are freed.** The operating system lets one program keep only a limited number of files open.

After `close()`, the file object refuses to work. Continuing the session above:

```python
>>> f.closed
True
>>> f.write("One more line\n")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: I/O operation on closed file.
```

`f.closed` is `True` once the file has been closed.

### The with statement: closing automatically

::: definition
A **`with` statement** opens a file, runs the indented block under it, and then closes the file **automatically** when the block ends, even if an error happens inside the block.

Form: `with open(name, mode, encoding="utf-8") as f:` followed by an indented block that uses `f`.
:::

```python
>>> with open("rules.txt", "w", encoding="utf-8") as f:
...     f.write("Practical exam on Monday.\n")
...
26
>>> f.closed
True
```

We never called `close()`; the `with` statement did it for us when the block ended.

| Criterion | Manual `open()` ... `close()` | `with open(...) as f:` |
|---|---|---|
| Who closes the file | you must call `f.close()` | Python, at the end of the block |
| If you forget | data may stay in the buffer | nothing to forget |
| If an error happens before `close()` | `close()` is skipped, file stays open | file is still closed |
| Lines of code | one more | one fewer |
| Recommended | only for short shell tests | yes, in all programs |

```mermaid
%% caption: Figure 7.3 — Life of a file in a program
flowchart LR
  A["open(name, mode)"] --> B[File object f]
  B --> C[Read or write]
  C --> D["close(), or end of with"]
  D --> E[Data safe on disk]
```

::: {.example title="Writing the lab notice with three tools"}
The lab assistant wants a file `lab_notice.txt` with a heading, two rules and the lab timing.

1. **Choose the mode.** A fresh notice should replace any old one, so use `"w"`.
2. **Use `with`**, so the file is closed even if something goes wrong.
3. **Write the heading with `write()`.** It adds no newline, so we put `\n` at the end ourselves.
4. **Write the rules with `writelines()`.** The rules are already in a list, and each string already ends with `\n`.
5. **Write the timing with `print(..., file=f)`.** `print()` adds the space between values and the final newline itself.

```python
# lab_notice.py - write a notice with three different tools
rules = ["1. No food or drinks.\n", "2. Shut down after use.\n"]

with open("lab_notice.txt", "w", encoding="utf-8") as f:
    f.write("COMPUTER LAB NOTICE\n")             # write() adds no newline: we add \n
    f.writelines(rules)                           # writes each string in the list
    print("Timing:", "10 AM to 4 PM", file=f)     # print() adds the space and newline

print("Notice saved.")
```

Output:

```text
Notice saved.
```

6. **Check the file.** Only `Notice saved.` appears on the screen; everything else went into the file. Now `lab_notice.txt` contains:

```text
COMPUTER LAB NOTICE
1. No food or drinks.
2. Shut down after use.
Timing: 10 AM to 4 PM
```
:::

::: try
Write `shopping.py` that saves three items, `rice`, `dal` and `oil`, one per line, in `shopping.txt`, and then prints `List saved`. Step 1: `with open("shopping.txt", "w", encoding="utf-8") as f:`. Step 2: inside the block, write each item followed by `"\n"`. Finish the program and state exactly what the file contains.
:::

::: misconception
"`write()` works like `print()`, so each call starts a new line." It is tempting because both put text somewhere. But `write()` writes exactly the characters you give it and nothing more. `f.write("rice")` followed by `f.write("dal")` gives `ricedal` on one line. Add `"\n"` yourself, or use `print(..., file=f)`.
:::

::: misconception
"Opening a file in `w` mode is safe; it just lets me write." In fact `w` **empties** an existing file the moment it is opened, before you write anything. Use `a` to add to a file (7.4) and `x` to create a file only if it does not already exist.
:::

::: keyidea
Open a file with `with open(name, mode, encoding="utf-8") as f:`, write strings with `write()` (adding `\n` yourself), and let the `with` statement close the file so that the buffer is saved.
:::

::: check
1. Explain why data written with `write()` may be missing from the disk if the program crashes before `close()`.
2. Which mode would you choose to save a new report without any risk of destroying an old report with the same name? What happens if the old file exists?
3. A student writes `f = open("C:\new\data.txt", "w")` on Windows and gets an error. Explain the cause and give two fixes.
:::

## 7.2 Writing numbers to a file
Hari's shop sold momo worth Rs 4200 on Sunday. He tries to save the number with `f.write(4200)`. Python refuses. Why can a file not hold the number 4200 directly?

```python
>>> f = open("sales.txt", "w", encoding="utf-8")
>>> f.write(4200)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: write() argument must be str, not int
>>> f.write(str(4200) + "\n")
5
>>> f.close()
```

::: definition
A text file can store only **characters**. To write a number, first convert it to a string with **`str()`**, or put it in an f-string. The number 4200 becomes the four characters `'4'`, `'2'`, `'0'`, `'0'`.

A **file format** is the agreed layout of data in a file, for example "one number per line" or "numbers separated by commas". The program that reads the file must know the format.
:::

In plain words: in a text file, 4200 is not a number; it is four digit characters. You convert it on the way in, and you will convert it back on the way out (7.3).

```mermaid
%% caption: Figure 7.4 — A number on its way into a text file
flowchart LR
  A["4200 (int)"] --> B["str(): '4200'"]
  B --> C[add a newline]
  C --> D["f.write()"]
  D --> E[one line in file]
```

### One number per line
The simplest format puts one number on each line. A loop writes each number, converted to a string, followed by `\n`:

```python
# save_sales.py - save one week's momo sales (Rs), one number per line
sales = [4200, 3900, 5100, 4800, 6100, 7200, 6600]

with open("sales.txt", "w", encoding="utf-8") as f:
    for amount in sales:
        f.write(str(amount) + "\n")

print(len(sales), "numbers saved")
```

Output:

```text
7 numbers saved
```

Now `sales.txt` contains:

```text
4200
3900
5100
4800
6100
7200
6600
```

Mode `w` replaced the single line `4200` that the shell session above had written. Two other ways give the same file: `f.write(f"{amount}\n")` with an f-string, or `print(amount, file=f)`, because `print()` converts numbers to text itself.

### Several numbers on one line
Sometimes all values belong on one line, separated by spaces or commas.

::: definition
**`sep.join(list_of_strings)`** is a string method that joins the strings in the list into one string, with `sep` between them. Every item must already be a string.

A **CSV file** (comma-separated values) is a text file in which the values on each line are separated by commas, such as `Sita,78,92`. Spreadsheet programs such as Excel can open it.
:::

```python
>>> marks = [78, 92, 65]
>>> [str(m) for m in marks]
['78', '92', '65']
>>> " ".join(["78", "92", "65"])
'78 92 65'
>>> ",".join([str(m) for m in marks])
'78,92,65'
>>> ",".join(marks)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: sequence item 0: expected str instance, int found
```

The list comprehension from Unit 5 converts every number first; `join()` refuses numbers.

For money with paisa, use an f-string with `.2f` (Unit 2), so that every price has two decimal places:

```python
# save_prices.py - save prices with two decimal places, separated by commas
prices = [180, 120.5, 45.25, 60]

line = ",".join([f"{p:.2f}" for p in prices])
with open("prices.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
```

Output:

```text
180.00,120.50,45.25,60.00
```

Now `prices.txt` contains:

```text
180.00,120.50,45.25,60.00
```

| Criterion | One per line | Spaces on one line | Commas (CSV) |
|---|---|---|---|
| Example | `78` newline `92` newline `65` | `78 92 65` | `78,92,65` |
| How to write | loop: `str(n) + "\n"` | `" ".join(...)` | `",".join(...)` |
| How to read back (7.3) | loop over lines | `split()` | `split(",")` |
| Best for | a long list of single values | a short row of values | rows of several fields, such as name and marks |
| Values may contain spaces? | yes | no | yes, but not commas |

::: {.example title="Saving test marks with a function"}
A teacher wants a reusable function that saves any list of marks, one per line, and reports how many it saved.

1. **Design the function** (Unit 5). It needs two parameters, the file name and the list, and it returns the count.
2. **Open with `w`**, because each save should replace the old list.
3. **Write each mark as text.** The f-string `f"{n}\n"` converts the number and adds the newline in one step.
4. **Return** `len(numbers)`, so the caller can print a message.

```python
# save_marks.py - save marks of five students, one per line
def save_numbers(filename, numbers):
    """Write each number on its own line; return how many were written."""
    with open(filename, "w", encoding="utf-8") as f:
        for n in numbers:
            f.write(f"{n}\n")
    return len(numbers)

count = save_numbers("marks.txt", [78, 92, 65, 88, 45])
print("Saved", count, "marks")
```

Output:

```text
Saved 5 marks
```

Now `marks.txt` contains:

```text
78
92
65
88
45
```

5. **Reuse.** The same function can save sales, prices or temperatures: `save_numbers("sales.txt", sales)`. We read `marks.txt` back in 7.3.
:::

::: try
Write `squares.py` that saves the squares of the numbers 1 to 5, one per line, in `squares.txt`. Step 1: loop with `for n in range(1, 6):`. Step 2: inside the loop, write `str(n * n) + "\n"`. Finish the program, make it print `Done`, and state what the file contains.
:::

::: misconception
"The file stores 78 as one number, so it takes the same space as any other number." In a text file, `78` is the characters `7` and `8`, plus a line ending: 3 bytes on Linux/macOS, 4 on Windows. 1000000 takes 8 bytes (9 on Windows). Check it:

```python
# Size of marks.txt in bytes
import os
print(os.path.getsize("marks.txt"))
```

This prints 15 on Linux/macOS: five marks of two digits, each with a 1-byte newline, 5 × 3 = 15 bytes. On Windows it prints 20, because each line ending takes 2 bytes: 5 × 4 = 20 bytes.
:::

::: keyidea
A text file holds only characters, so convert every number with `str()` or an f-string, and choose a clear format (one per line, spaces or commas) that the reading program will understand.
:::

::: check
1. Explain why `f.write(250)` raises a `TypeError`, and write two correct versions.
2. Which format would you choose to store each student's name and three marks, and why?
3. What does `"-".join(["2026", "11", "27"])` give? What goes wrong with `"-".join([2026, 11, 27])`?
:::

## 7.3 Reading numbers from a file
`marks.txt` now holds five marks. Tomorrow the teacher wants the class average. The program must open the file, read the lines, turn the text back into numbers and calculate. What could go wrong on the way?

::: definition
**Reading** a file means copying its contents into your program as strings. Open the file in mode `"r"` (the default).

**End of file (EOF)** is the position after the last character. Reading at EOF gives the empty string `''`.

- **`f.read()`** returns the whole rest of the file as one string.
- **`f.read(n)`** returns at most the next `n` characters.
- **`f.readline()`** returns the next line, **including** its `\n`.
- **`f.readlines()`** returns a list of all remaining lines, each with its `\n`.
:::

In plain words: reading always gives you text. Numbers come back as strings such as `'78\n'`, and you must convert them yourself.

### The four reading tools
The file `menu.txt` contains:

```text
Momo
Chowmein
Thukpa
```

Here each tool reads `menu.txt`. Remember that every read moves the file pointer forward.

```python
>>> f = open("menu.txt", encoding="utf-8")
>>> f.read()
'Momo\nChowmein\nThukpa\n'
>>> f.read()
''
>>> f.close()
>>> f = open("menu.txt", encoding="utf-8")
>>> f.read(4)
'Momo'
>>> f.readline()
'\n'
>>> f.readline()
'Chowmein\n'
>>> f.readlines()
['Thukpa\n']
>>> f.readline()
''
>>> f.close()
```

Notice:

- The second `read()` gives `''`: the pointer is already at EOF.
- `read(4)` stops in the middle of the first line, so the next `readline()` returns only what is left of it: `'\n'`.
- `readlines()` returns only the **remaining** line.

| Tool | Returns | Reads | Good for |
|---|---|---|---|
| `read()` | one `str` | everything left | small files; numbers on one line |
| `read(n)` | one `str` of up to `n` characters | `n` characters | fixed-size pieces |
| `readline()` | one `str` ending in `\n` (`''` at EOF) | one line | a header line, or one line at a time |
| `readlines()` | a `list` of `str` | all lines left | when you need all lines in a list |
| `for line in f:` | one line per loop | one line at a time | large files: uses little memory |

### Looping over the file object
A file object can be used directly in a `for` loop. Each time round, the loop variable holds the next line, `\n` included:

```python
# show_menu.py - go through a file line by line
with open("menu.txt", encoding="utf-8") as f:
    for line in f:
        print(line)
```

Output:

```text
Momo

Chowmein

Thukpa
```

The blank lines appear because each line already ends with `\n`, and `print()` adds a second newline. The cure is `strip()`.

### strip() and split()

::: definition
**`s.strip()`** returns a copy of the string `s` without spaces, tabs and newlines at the start and the end. **Whitespace** is the name for these invisible characters.

**`s.split()`** returns a list of the words in `s`, cutting at any whitespace. **`s.split(",")`** cuts at every comma instead.
:::

```python
>>> line = "  78\n"
>>> line.strip()
'78'
>>> "Sita 78 92".split()
['Sita', '78', '92']
>>> "180.00,120.50,45.25".split(",")
['180.00', '120.50', '45.25']
>>> int("78\n")
78
>>> float(" 45.25 ")
45.25
>>> int("78.5")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '78.5'
```

`int()` and `float()` ignore whitespace around a number, so `int("78\n")` works. But `int()` refuses a decimal point; use `float()` for values such as prices. A **`ValueError`** means the value has the right type (a string) but the wrong content for the job.

```mermaid
%% caption: Figure 7.5 — From a line of text to a number
flowchart LR
  A["line: 78 plus newline"] --> B["strip(): '78'"]
  B --> C["int(): 78"]
  C --> D[add to total]
  E["'Sita 78'"] --> F["split(): ['Sita', '78']"]
  F --> C
```

```python
# show_menu2.py - number each item, without the extra blank lines
count = 0
with open("menu.txt", encoding="utf-8") as f:
    for line in f:
        count = count + 1
        print(count, line.strip())
```

Output:

```text
1 Momo
2 Chowmein
3 Thukpa
```

### Sum, average, maximum and minimum

::: {.example title="Statistics from marks.txt"}
Find the total, average, highest and lowest marks in `marks.txt`, which 7.2 created (78, 92, 65, 88, 45, one per line).

1. **Open for reading** with `with`, so the file is closed afterwards.
2. **Loop over the lines.** Each `line` is a string such as `'78\n'`.
3. **Convert and collect.** `int(line)` turns `'78\n'` into `78`; `append()` stores it in a list (Unit 5).
4. **Calculate** with the built-in functions `sum()`, `len()`, `max()` and `min()` from Unit 5.

```python
# marks_stats.py - read marks.txt and find total, average, highest and lowest
marks = []
with open("marks.txt", encoding="utf-8") as f:
    for line in f:
        marks.append(int(line))      # int() ignores the "\n" at the end

total = sum(marks)
print("Marks:", marks)
print("Total:", total)
print("Average:", total / len(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))
```

Output:

```text
Marks: [78, 92, 65, 88, 45]
Total: 368
Average: 73.6
Highest: 92
Lowest: 45
```

5. **Check by hand.** 78 + 92 + 65 + 88 + 45 = 368, and 368 / 5 = 73.6. The file held text; the list holds real numbers.
:::

### The classic bug: a blank line
Files typed by people often contain a blank line, for example when someone presses Enter twice.

The file `marks2.txt` contains:

```text
78
92

65
88
```

```python
# marks_bug.py - crashes on the blank line
total = 0
with open("marks2.txt", encoding="utf-8") as f:
    for line in f:
        total = total + int(line)
print("Total:", total)
```

Output:

```text
Traceback (most recent call last):
  File ".../marks_bug.py", line 5, in <module>
    total = total + int(line)
                    ^^^^^^^^^
ValueError: invalid literal for int() with base 10: '\n'
```

(Python shows your file's full folder path where these notes show `...`.) The third line is just `'\n'`. After ignoring the whitespace, nothing is left, and `int()` cannot turn nothing into a number. The fix: strip each line, and skip it with `continue` (Unit 4) if it is empty.

```python
# marks_fixed.py - skip blank lines before converting
total = 0
count = 0
with open("marks2.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":              # blank line: nothing to convert
            continue
        total = total + int(line)
        count = count + 1
print("Count:", count, "Total:", total, "Average:", total / count)
```

Output:

```text
Count: 4 Total: 323 Average: 80.75
```

### Numbers on one line
If the numbers are separated by spaces, read the whole file and split it.

The file `units.txt` contains:

```text
112 98 130 125
```

```python
# units_avg.py - electricity units for four months, separated by spaces
with open("units.txt", encoding="utf-8") as f:
    parts = f.read().split()        # split() cuts at spaces and newlines
units = [int(p) for p in parts]
print(units)
print("Average units:", sum(units) / len(units))
```

Output:

```text
[112, 98, 130, 125]
Average units: 116.25
```

`split()` with no argument also ignores the final `\n`, so no `strip()` is needed here.

### Names and numbers on each line

::: {.example title="Finding the topper"}
The file `results.txt` contains:

```text
Sita 78
Ram 92
Gita 65
Hari 88
```

Find the student with the highest mark.

1. **Split each line** into the name and the mark: `"Sita 78".split()` gives `['Sita', '78']`.
2. **Unpack** the two items into two variables, as with tuples in Unit 6, and convert the mark with `int()`.
3. **Store** them in a dictionary `name -> mark` (Unit 6).
4. **Find the topper.** `max()` accepts `key=` just like `sorted()` in Unit 5. Looping over a dictionary gives its keys, so `max(scores, key=scores.get)` compares the keys (the names) by their values (the marks) and returns the name with the largest mark.

```python
# topper.py - read names and marks into a dictionary
scores = {}
with open("results.txt", encoding="utf-8") as f:
    for line in f:
        name, mark = line.split()       # "Sita 78\n" -> "Sita", "78"
        scores[name] = int(mark)

print(scores)
best = max(scores, key=scores.get)
print("Topper:", best, "with", scores[best])
```

Output:

```text
{'Sita': 78, 'Ram': 92, 'Gita': 65, 'Hari': 88}
Topper: Ram with 92
```
:::

### Reading records into a nested dictionary
A line can hold several fields. Then each student becomes a small dictionary inside a bigger one: a **nested dictionary** (Unit 6).

The file `subjects.txt` contains:

```text
Sita,78,92
Ram,85,74
```

```python
# nested_read.py - each line "name,maths,science" becomes a nested dictionary
students = {}
with open("subjects.txt", encoding="utf-8") as f:
    for line in f:
        name, maths, science = line.strip().split(",")
        students[name] = {"maths": int(maths), "science": int(science)}

print(students)
for name, marks in students.items():
    print(name, "total:", marks["maths"] + marks["science"])
```

Output:

```text
{'Sita': {'maths': 78, 'science': 92}, 'Ram': {'maths': 85, 'science': 74}}
Sita total: 170
Ram total: 159
```

`split(",")` gives three strings, which are unpacked into three variables. The outer key is the name; the inner dictionary holds that student's marks by subject.

### When the file is missing: FileNotFoundError
What if the file name is wrong, or the file is in another folder?

```python
# open_missing.py - the file name is wrong
with open("marks_2025.txt", encoding="utf-8") as f:
    print(f.read())
```

Output:

```text
Traceback (most recent call last):
  File ".../open_missing.py", line 2, in <module>
    with open("marks_2025.txt", encoding="utf-8") as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'marks_2025.txt'
```

::: definition
An **exception** is an error that happens while a program runs, such as `ValueError`, `TypeError` or `FileNotFoundError`. If nothing handles it, Python stops the program and prints a **traceback**: a report of where the error happened, ending with the exception's name and message.

A **`try`/`except` statement** handles an exception. Python runs the `try` block. If the named exception happens there, Python jumps to the `except` block instead of stopping, and then the program continues after the statement.
:::

```python
# safe_open.py - handle a missing file politely
filename = "marks_2025.txt"
try:
    with open(filename, encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Sorry,", filename, "was not found. Check the name and the folder.")
print("Program continues.")
```

Output:

```text
Sorry, marks_2025.txt was not found. Check the name and the folder.
Program continues.
```

```mermaid
%% caption: Figure 7.6 — How try and except work
flowchart TD
  A[Run the try block] --> B{Exception?}
  B -->|No| D[Skip except block]
  B -->|FileNotFoundError| C[Run except block]
  C --> E[Continue after try]
  D --> E
```

Name the exception after `except`, as above. Then other mistakes, such as a typing error in your code, still show their normal traceback and are not hidden. You can write several `except` blocks, for example one for `FileNotFoundError` and one for `ValueError`.

::: try
`prices.txt` (from 7.2) holds one line: `180.00,120.50,45.25,60.00`. Write `prices_total.py` that prints the total price with two decimal places. Step 1: `line = f.read().strip()` inside a `with` block. Step 2: `parts = line.split(",")`. Finish the program: convert each part with `float()`, add them, and print `Total: Rs` followed by the total. State the output.
:::

::: misconception
"`read()` gives me the numbers in the file." It gives you **one string**, such as `'78\n92\n65\n88\n45\n'`. Adding strings joins them, so `"78" + "92"` is `"7892"`, not `170`. Always convert with `int()` or `float()` before you calculate.
:::

::: misconception
"`readline()` and `readlines()` are the same." `readline()` returns **one** line as a string; `readlines()` returns **all** remaining lines as a list. Both keep the `\n` at the end of each line.
:::

::: keyidea
Reading gives text: strip each line, skip blanks, split it if it has several values, convert with `int()` or `float()`, and use `try`/`except FileNotFoundError` when the file might be missing.
:::

::: check
1. A file `n.txt` contains `10`, a blank line and `20`, one per line. Explain what goes wrong with a loop that does `total = total + int(line)` for every line, and how to fix it.
2. Which reading tool would you choose for (a) a 2 GB log file (b) a file with only one line of numbers? Why?
3. After `f.read(3)` on a file containing `Kathmandu\n`, what does `f.readline()` return? Explain.
:::

## 7.4 Appending data
Every evening Sita saves her day's expenses with a program that opens `expenses.txt` in mode `w`. On Tuesday she looks for Monday's expenses, but the file holds only Tuesday's. Where did Monday go?

::: definition
To **append** means to add new data at the **end** of a file, keeping everything already in it. Mode `"a"` opens a file for appending. If the file does not exist, `"a"` creates it.

A **log** is a file to which a program keeps adding one **record** (one line of related values, such as an item and its price) each time something happens.
:::

In plain words: `w` throws the old page away and gives you a clean one. `a` gives you the same page with the pen at the bottom.

### w overwrites, a appends
Here the same two writes are done with `w` and then with `a`. A small function `show()` (Unit 5) prints a file:

```python
>>> def show(name):
...     with open(name, encoding="utf-8") as f:
...         print(f.read(), end="")
...
>>> with open("log_w.txt", "w", encoding="utf-8") as f:
...     f.write("Day 1\n")
...
6
>>> with open("log_w.txt", "w", encoding="utf-8") as f:
...     f.write("Day 2\n")
...
6
>>> show("log_w.txt")
Day 2
>>> with open("log_a.txt", "a", encoding="utf-8") as f:
...     f.write("Day 1\n")
...
6
>>> with open("log_a.txt", "a", encoding="utf-8") as f:
...     f.write("Day 2\n")
...
6
>>> show("log_a.txt")
Day 1
Day 2
```

The second `w` emptied `log_w.txt`, so "Day 1" is lost. With `a`, both lines survive.

```mermaid
%% caption: Figure 7.7 — Mode w versus mode a on an existing file
flowchart TD
  A[File holds Day 1] --> B{Open mode?}
  B -->|w| C[File emptied]
  C --> D[Write Day 2]
  D --> E[File: Day 2]
  B -->|a| F[Pointer at end]
  F --> G[Write Day 2]
  G --> H[File: Day 1, Day 2]
```

| Criterion | `w` | `a` | `x` |
|---|---|---|---|
| File exists | emptied, then written | kept; new data at the end | error: `FileExistsError` |
| File missing | created | created | created |
| Where writes go | from the start | always at the end | from the start |
| Typical use | a fresh report each time | logs, diaries, adding records | "create once, never overwrite" |
| Risk | loses old data | file grows forever | stops if the file exists |

### An expense log in rupees

::: {.example title="Sita's expense log"}
Sita wants to type each expense as it happens and keep a running log, then see the total spent on each item.

1. **Choose the format.** One record per line, item and amount separated by a comma: `momo,180.00`. An item name may contain a space (`bus fare`), so commas are safer than spaces.
2. **Choose the mode.** Each run must add to the log, never erase it, so use `"a"`. The first run creates the file.
3. **Write the adding program.** It asks for one expense with `input()` (Unit 2) and appends one line.

```python
# expense_add.py - add one expense to the log (run it once per expense)
item = input("Item: ")
amount = float(input("Amount (Rs): "))

with open("expenses.txt", "a", encoding="utf-8") as f:
    f.write(f"{item},{amount:.2f}\n")

print(f"Saved: {item}, Rs {amount:.2f}")
```

Sample runs (the program is run four times):

```text
Item: momo
Amount (Rs): 180
Saved: momo, Rs 180.00

Item: bus fare
Amount (Rs): 25
Saved: bus fare, Rs 25.00

Item: notebook
Amount (Rs): 85.5
Saved: notebook, Rs 85.50

Item: momo
Amount (Rs): 150
Saved: momo, Rs 150.00
```

Now `expenses.txt` contains:

```text
momo,180.00
bus fare,25.00
notebook,85.50
momo,150.00
```

4. **Write the report program.** It reads each record, splits it at the comma, and adds the amount to a dictionary entry for the item (Unit 6). `per_item.get(item, 0)` gives 0 the first time an item appears.

```python
# expense_report.py - total spending, and spending per item
total = 0
per_item = {}                              # item -> amount spent
with open("expenses.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        item, amount = line.split(",")     # "momo,180.00" -> "momo", "180.00"
        amount = float(amount)
        total = total + amount
        per_item[item] = per_item.get(item, 0) + amount

for item, amount in per_item.items():
    print(f"{item}: Rs {amount:.2f}")
print(f"Total: Rs {total:.2f}")
```

Output:

```text
momo: Rs 330.00
bus fare: Rs 25.00
notebook: Rs 85.50
Total: Rs 440.50
```

5. **Check.** Momo: 180 + 150 = 330. Total: 330 + 25 + 85.50 = 440.50. Because of mode `a`, all four runs are in the file.
:::

### Copying a file
A backup copy protects the log. Copying means reading from one file and writing to another. One `with` statement can open two files, separated by a comma:

```python
# copy_file.py - make a backup copy of a text file
source = "expenses.txt"
target = "expenses_backup.txt"

count = 0
with open(source, encoding="utf-8") as src, open(target, "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line)          # each line already ends with "\n"
        count = count + 1

print("Copied", count, "lines from", source, "to", target)
```

Output:

```text
Copied 4 lines from expenses.txt to expenses_backup.txt
```

Now `expenses_backup.txt` contains:

```text
momo,180.00
bus fare,25.00
notebook,85.50
momo,150.00
```

Reading line by line keeps memory use small, even for a huge file. A picture or song is a binary file, so copy it in binary mode (`rb` and `wb`). Then `read()` returns a **bytes** object (raw bytes, written like `b'...'`), and no encoding is given. Here `logo.png` is a picture of 2,048 bytes:

```python
# copy_photo.py - copy any file, here a picture, byte for byte
with open("logo.png", "rb") as src:
    data = src.read()            # a bytes object, not a str
with open("logo_copy.png", "wb") as dst:
    dst.write(data)
print("Copied", len(data), "bytes")
```

Output:

```text
Copied 2048 bytes
```

The same binary-mode program copies a text file too, since every file is bytes on the disk.

::: try
Write a function `mark_present(name)` that appends `name` and a newline to `attendance.txt`. Call it for `"Sita"`, `"Ram"` and `"Gita"`, then read the file and print how many names it holds. Step 1: `def mark_present(name):` followed by `with open("attendance.txt", "a", encoding="utf-8") as f:`. Finish the program. What is printed if the program is run twice?
:::

::: misconception
"Mode `a` adds a new line for me." It does not: `a` only moves the pointer to the end. If the last record has no `\n`, the next record is glued to it, as in `momo,180.00bus fare,25.00`. End every record with `"\n"`.
:::

::: misconception
"With `a` I can add a line in the middle of the file." In modes `a` and `a+`, **every** write goes to the end, even after a `seek()`. To insert in the middle, read the whole file, change the list of lines, and write everything back with `w`.
:::

::: keyidea
Use `a` to add records to the end of a file and keep what is there; use `w` only when you really want to replace the whole file.
:::

::: check
1. Sita's program used `w` for her daily log. Explain exactly what happened to Monday's data, and fix the program.
2. Which mode would you choose for (a) a daily attendance log (b) a report rebuilt every night (c) a settings file that must be created once and never overwritten? Justify each.
3. Why is a comma a better separator than a space for the expense log?
:::

## 7.5 seek() function
You open `tasks.txt` in mode `w+`, write two tasks, and call `read()` to check them. You get `''`, an empty string. The tasks were written, so why can you not read them?

The answer is the file pointer from 7.1. After writing, the pointer is at the end of the file, and reading at EOF gives `''`. You need a way to move the pointer back.

::: definition
**`f.tell()`** returns the current position of the file pointer. The start is position 0. In binary mode, the position is the number of bytes from the start. In text mode, it is a position marker that you should give back to `seek()` (see below).

**`f.seek(offset, whence)`** moves the file pointer and returns the new position.

- **`offset`** is how far to move.
- **`whence`** ("from where") says where to count from: `0` = the start of the file (the default), `1` = the current position, `2` = the end of the file.
:::

In plain words: `tell()` asks "where am I?" and `seek()` says "go there". `seek(0)` means "go back to the beginning", which is the most common use.

| Call | Meaning | Allowed in text mode? |
|---|---|---|
| `f.seek(0)` | go to the start | yes |
| `f.seek(n)` | go to position `n` from the start | yes, if `n` came from `tell()` (see below) |
| `f.seek(0, 1)` | stay where you are | yes |
| `f.seek(0, 2)` | go to the end | yes |
| `f.seek(5, 1)` | move 5 forward from here | no: binary mode only |
| `f.seek(-7, 2)` | go 7 back from the end | no: binary mode only |

### Re-reading after writing: w+ and seek(0)

```python
>>> f = open("tasks.txt", "w+", encoding="utf-8")
>>> f.write("Pay college fee\nBuy notebook\n")
29
>>> f.read()
''
>>> f.seek(0)
0
>>> f.read()
'Pay college fee\nBuy notebook\n'
>>> f.close()
```

After writing 29 characters, the pointer is at the end of the file. (`f.tell()` there would give 29 on Linux/macOS and 31 on Windows, where each of the two line endings takes 2 bytes.) `read()` at the end gives `''`. `seek(0)` moves it to the start, and `read()` now returns everything. In the shell, `seek()` shows its return value, the new position.

```mermaid
%% caption: Figure 7.8 — The file pointer in tasks.txt
flowchart LR
  A["0: start"] -->|"write() 29 chars"| B["end of file"]
  B -->|"read() gives ''"| B
  B -->|"seek(0)"| A
  A -->|"read() gives all"| B
```

The same problem appears with `a+`. The pointer starts at the end, so read after `seek(0)`:

```python
>>> f = open("log_a.txt", "a+", encoding="utf-8")
>>> f.read()
''
>>> f.seek(0)
0
>>> f.read()
'Day 1\nDay 2\n'
>>> f.close()
```

### tell() while reading
The safe way to come back to a place in a text file is to **save** the position from `tell()` in a variable and later give it to `seek()`. You never need to work out the number yourself. Here `menu.txt` from 7.3 is read again. The program uses **`repr(s)`**, a built-in function that returns the string `s` as the shell would show it: with quotes and with `\n` visible, so an empty string prints as `''`.

```python
# positions.py - remember a place with tell(), return to it with seek()
with open("menu.txt", encoding="utf-8") as f:
    print(f.tell())                 # 0: the start of the file
    print(f.readline(), end="")     # line 1
    pos = f.tell()                  # remember where line 2 starts
    print(f.readline(), end="")     # line 2
    f.seek(0, 2)                    # jump to the end
    print(repr(f.read()))           # nothing is left to read
    f.seek(pos)                     # go back to the remembered place
    print(f.readline(), end="")     # line 2 again
```

Output:

```text
0
Momo
Chowmein
''
Chowmein
```

The output is the same on every system. Only the number stored in `pos` differs: `Momo` and its line ending take 5 bytes on Linux/macOS and 6 on Windows, so `pos` is 5 or 6. Because the program never types that number itself, it works on both.

### Text-mode rules for seek()
In **text mode**, `tell()` returns a position marker that you should treat as a secret code (Python's documentation calls it an *opaque* number). For a UTF-8 file it is usually the byte position, not the character position, but the only safe use is to give it back to `seek()`. Python keeps you safe by allowing only:

- `seek(0)`, `seek(0, 1)` and `seek(0, 2)`, and
- `seek(n)` where `n` is a number that `tell()` gave you.

The official documentation says any other offset in text mode gives "undefined behaviour": it may work, fail, or read wrong characters. Nonzero moves from the current position or the end raise an error at once:

```python
>>> f = open("menu.txt", encoding="utf-8")
>>> f.seek(-7, 2)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
io.UnsupportedOperation: can't do nonzero end-relative seeks
>>> f.close()
```

`io.UnsupportedOperation` is the exception raised when a file object cannot do the requested operation.

In **binary mode**, positions are plain byte counts, and every offset and `whence` value is allowed. This file is written in binary mode with no line ending, so the numbers are the same on every system:

```python
>>> with open("roll.bin", "wb") as f:
...     f.write(b"ROLL-2026-042")
...
13
>>> f = open("roll.bin", "rb")
>>> f.seek(-3, 2)
10
>>> f.read()
b'042'
>>> f.close()
```

`b"..."` is a bytes value (7.4). The file has 13 bytes; `seek(-3, 2)` goes 3 bytes back from the end, to position 13 − 3 = 10, and `read()` returns the last 3 bytes.

### Characters versus bytes with UTF-8
Why the rule? Because with UTF-8, one character can take more than one byte. `write()` counts characters, but for a UTF-8 file the text-mode positions of `tell()` and `seek()` are based on bytes. The text here has no line ending, so the numbers are the same on every system:

```python
>>> f = open("greet.txt", "w+", encoding="utf-8")
>>> f.write("Namaste नमस्ते")
14
>>> f.tell()
26
>>> f.seek(8)
8
>>> f.read()
'नमस्ते'
>>> f.seek(9)
9
>>> f.read()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<frozen codecs>", line 322, in decode
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xa4 in position 0: invalid start byte
>>> f.close()
```

"Namaste " is 8 characters and 8 bytes. नमस्ते is 6 characters (Python counts each letter and each sign, such as the halant ् and the vowel sign े, separately), each 3 bytes, so 18 bytes. In total: 14 characters but 8 + 18 = 26 bytes. `seek(8)` lands at the start of न, so the read works. `seek(9)` lands **inside** न, and the bytes there do not start a character, so Python raises a `UnicodeDecodeError`. This is why text mode only trusts positions from `tell()`. (The line `File "<frozen codecs>"` names the part of Python that decodes bytes; its line number may differ in your version.)

### Rewriting part of a file with r+
Mode `r+` reads and writes **without** emptying the file. A visitor counter is a good use.

The file `visits.txt` contains:

```text
99
```

```python
# counter.py - add 1 to the number stored in visits.txt
with open("visits.txt", "r+", encoding="utf-8") as f:
    count = int(f.read())        # read the old number; the pointer is now at the end
    count = count + 1
    f.seek(0)                    # go back to the start
    f.write(str(count) + "\n")   # overwrite the old number
    f.truncate()                 # cut off anything left after the pointer
print("Visits:", count)
```

Output:

```text
Visits: 100
```

Now `visits.txt` contains:

```text
100
```

Without `f.seek(0)`, the new number would be written after the old one, and the file would hold `99` and `100`. **`f.truncate()`** cuts the file off at the pointer, deleting anything after it. It is needed when the new text is shorter than the old text, for example when a count goes down from 100 to 99. The misconception below shows what happens without it.

::: {.interactive file="file-pointer.html"}
Suppose `visits.txt` holds `100` and a line ending. You open it with `r+`, write `"99\n"` and do not call `truncate()`. Predict what `f.seek(0)` and then `f.read()` give. On the page, choose "r+ only overwrites", change `f.write("7")` to `f.write("99\n")`, and check.
:::

::: {.example title="Two passes over the marks file"}
List the marks in `marks.txt` that are above the class average. To know the average you must read every mark first; then you must read the marks again to compare them.

1. **Pass 1.** Loop over the file, adding the marks and counting them. At the end, the pointer is at EOF.
2. **Rewind.** `f.seek(0)` moves the pointer back to the start. Without it, the second loop would run zero times, because reading at EOF gives nothing.
3. **Pass 2.** Loop again and print every mark above the average.

```python
# above_average.py - two passes over the same file with seek(0)
with open("marks.txt", encoding="utf-8") as f:
    total = 0
    count = 0
    for line in f:                  # pass 1: find the average
        total = total + int(line)
        count = count + 1
    average = total / count
    print("Average:", average)

    f.seek(0)                       # rewind to the start
    for line in f:                  # pass 2: marks above the average
        if int(line) > average:
            print(int(line), "is above average")
```

Output:

```text
Average: 73.6
78 is above average
92 is above average
88 is above average
```

4. **Compare.** You could also close and reopen the file, or keep the marks in a list. `seek(0)` is the cheapest: the file stays open and nothing extra is stored in memory.
:::

::: try
`city.txt` contains two lines, `Kathmandu` and `Pokhara`. Write `city.py` that opens it and prints, in order: `f.read(4)`, then `f.tell()`, then `f.readline()`; then saves `pos = f.tell()`, prints `f.readline()`, jumps to the end with `f.seek(0, 2)`, prints `f.read()`, goes back with `f.seek(pos)` and prints `f.readline()`. Print each string with `repr()` so that you can see the `\n`. Step 1: `f.read(4)` gives `'Kath'`, and `f.tell()` gives `4` on every system (no line ending has been passed yet). Predict the remaining output, and say which values would differ on Windows.
:::

::: misconception
"`r+` replaces the whole file with what I write." It only **overwrites** the characters under the pointer; the rest stays. If `visits.txt` holds `100` and you write just `7` at position 0, only the first character changes, and the count becomes 700:

```python
>>> f = open("visits.txt", "r+", encoding="utf-8")
>>> f.write("7")
1
>>> f.seek(0)
0
>>> f.read()
'700\n'
>>> f.close()
```

To replace a whole file with something shorter, open it with `w`, or call `f.truncate()` after writing, as `counter.py` does.
:::

::: keyidea
`tell()` reports the file pointer and `seek(offset, whence)` moves it; in text mode use only `seek(0)`, `seek(0, 2)` or a position from `tell()`, because UTF-8 characters can take more than one byte.
:::

::: check
1. Explain why `read()` straight after `write()` in mode `w+` returns `''`, and how to fix it.
2. What goes wrong with `f.seek(-10, 2)` on a file opened with `"r"`? Which mode would allow it?
3. A file holds `Rs 1500` and a program opens it with `r+` and writes `Rs 900` at position 0. What does the file then hold? What should the program have done?
:::

## Connections
This last unit brought the whole course together. Unit 2 gave you strings, the escape sequence `\n`, `str()`, `int()`, `float()` and f-strings: files are made of strings, so every number had to be converted on the way in and out. Unit 4's loops walked through files line by line, and `continue` skipped blank lines. Unit 5's functions (`save_numbers`, `mark_present`, `show`) and lists, with `sum()`, `max()` and `min()`, turned a file into statistics. Unit 6's tuple unpacking and dictionaries turned records such as `momo,180.00` into totals per item.

There is no next unit, but files lead straight on to further study. The standard library has a `csv` module for CSV files with quoted commas, a `json` module for saving lists and dictionaries in one step, and `pathlib` for working with paths. You met `try`/`except` here; a full study of exceptions (`else`, `finally`, raising your own) comes in a later Python course. Beyond files, real systems store data in **databases**, which Python reaches with the built-in `sqlite3` module. In industry, almost every program reads or writes files: logs, configuration files, reports and data exports.

## Summary
- A file stores data on a disk so that it survives after the program ends; text files hold readable characters, binary files hold raw bytes.
- A relative path such as `marks.txt` is searched for in the current working directory; in Windows paths, use a raw string `r"C:\..."` or forward slashes.
- `open(name, mode, encoding="utf-8")` returns a file object; `r` reads, `w` empties and writes, `a` appends, `x` creates only a new file, and a `+` adds the missing reading or writing ability.
- `write()` and `writelines()` add no newline, and `write()` returns the number of characters written; `print(..., file=f)` adds spaces and a newline.
- Written data waits in a buffer until `flush()` or `close()`; the `with` statement closes the file automatically, even after an error.
- A text file holds only characters, so numbers must be converted with `str()` or an f-string when writing and with `int()` or `float()` when reading.
- `read()`, `read(n)`, `readline()` and `readlines()` all return strings (or a list of strings) and move the file pointer; at EOF they return `''` or `[]`.
- Strip each line and skip blanks, because `int("\n")` raises a `ValueError`; use `try`/`except FileNotFoundError` when a file may be missing.
- Mode `a` keeps old data and always writes at the end, which suits logs; mode `w` throws the old data away.
- `tell()` gives the pointer's position and `seek(offset, whence)` moves it; in text mode only `seek(0)`, `seek(0, 2)` or a position from `tell()` is safe, because a UTF-8 character can take several bytes.

## Key terms
| Term | Meaning |
|---|---|
| File | a named collection of data on a storage device that stays after the program ends |
| Text file | a file of readable characters, organised in lines |
| Binary file | a file of raw bytes, such as a picture or song |
| Byte | a group of 8 bits; the unit of file size |
| Path | the address of a file: its folders and name |
| Absolute path | a path that starts from the top of the disk |
| Relative path | a path that starts from the current working directory |
| Current working directory | the folder a running program uses to find relative paths |
| Raw string | a string with `r` before the quote, in which `\` is an ordinary character |
| `open()` | the built-in function that connects a program to a file and returns a file object |
| File object | the value a program uses to read from or write to an open file |
| Mode | a short string such as `"r"`, `"w"` or `"a"` that says how a file is opened |
| File pointer | the position in an open file where the next read or write happens |
| Truncate | to cut a file short; opening with `w` truncates it to nothing (empties it), and `f.truncate()` cuts it off at the pointer |
| Encoding | a rule that turns characters into bytes and back |
| UTF-8 | an encoding that can store every language; 1 to 4 bytes per character |
| `write()` | writes a string without adding a newline; returns the number of characters |
| `writelines()` | writes each string in a list, adding no newlines |
| `close()` | saves waiting data and releases the file |
| Buffer | memory where written data waits before going to the disk |
| `flush()` | sends buffered data to the disk without closing the file |
| `with` statement | opens a file and closes it automatically when the block ends |
| File format | the agreed layout of data in a file |
| `join()` | joins a list of strings into one string with a separator between them |
| CSV file | a text file with values separated by commas |
| End of file (EOF) | the position after the last character; reading there gives `''` |
| `read()` / `read(n)` | returns the rest of the file, or up to `n` characters, as one string |
| `readline()` | returns the next line, including its `\n` |
| `readlines()` | returns a list of all remaining lines |
| Whitespace | spaces, tabs and newlines |
| `strip()` | returns a copy of a string without whitespace at both ends |
| `split()` | cuts a string into a list at whitespace, or at a given separator |
| `ValueError` | an exception for a value of the right type but wrong content, such as `int("")` |
| Exception | an error that happens while a program runs |
| Traceback | Python's report of where an unhandled exception happened |
| `repr()` | returns a string as the shell shows it, with quotes and `\n` visible |
| `try`/`except` | a statement that handles a named exception instead of stopping the program |
| `FileNotFoundError` | the exception raised when a file to be read does not exist |
| Append | to add data at the end of a file, keeping its contents |
| Log | a file to which a program keeps adding records |
| Record | one line of related values in a file, such as an item and its price |
| bytes | the type of data read from a binary file, written like `b'...'` |
| `tell()` | returns the current position of the file pointer |
| `seek(offset, whence)` | moves the file pointer and returns the new position |
| Offset | how far `seek()` moves the pointer |
| whence | where `seek()` counts from: 0 start, 1 current position, 2 end |

## Practice questions

### Short answer
**Q1.** Differentiate between a text file and a binary file, with one example of each. *[2 marks · Understand]*

**Q2.** What happens when a file that already exists is opened in mode `w`? How is mode `a` different? *[2 marks · Understand]*

**Q3.** Why should a file be closed after use? Write the statement that closes a file automatically. *[2 marks · Understand]*

**Q4.** Write the output of the following shell session and explain the number shown. *[2 marks · Apply]*

```python
>>> f = open("fee.txt", "w", encoding="utf-8")
>>> f.write("Fee: Rs 4500\n")
```

**Q5.** Differentiate between `readline()` and `readlines()`. *[2 marks · Remember]*

**Q6.** What are `seek()` and `tell()` used for? What do `f.seek(0)` and `f.seek(0, 2)` do? *[2 marks · Remember]*

**Q7.** A program stops with `TypeError: write() argument must be str, not int` at the line `f.write(total)`. Explain the cause and correct the line so that the number is written on its own line. *[2 marks · Apply]*

### Medium answer
**Q8.** Explain the file opening modes `r`, `w`, `a`, `x`, `r+`, `w+` and `a+`, stating for each what happens when the file exists and when it does not. *[5 marks · Understand]*

**Q9.** Write a program that writes the numbers 1 to 10 to `numbers.txt`, one per line, then reads the file and prints the sum and the average of the numbers. Show the output. *[5 marks · Apply]*

**Q10.** Explain `seek(offset, whence)` and `tell()` with examples. Why does Python restrict `seek()` in text mode? *[5 marks · Understand]*

**Q11.** Write a function `read_numbers(filename)` that returns a list of the integers in a file with one number per line. It must skip blank lines and return an empty list if the file does not exist. Show a call. *[5 marks · Apply]* *(links Unit 5)*

**Q12.** A dictionary holds phone numbers: `{"Sita": "9841000001", "Ram": "9801000002"}`. Write a program that saves it in `contacts.txt` as `name,phone` lines, then reads the file back into a new dictionary and prints it. *[5 marks · Apply]* *(links Unit 6)*

### Long answer
**Q13.** Explain how a file is opened, written and closed in Python. Describe `write()`, `writelines()` and `print(..., file=f)`, the buffer, and the advantage of the `with` statement. Write a program that saves a three-line notice and show the file's contents. *[10 marks · Understand]*

**Q14.** Write a program that (a) saves the names and marks of four students in `class.txt`, one student per line; (b) reads the file back; (c) prints each student's grade (A for 80 or more, B for 60 or more, C for 40 or more, F below 40) using `if`-`elif`-`else`; and (d) prints the class average and the topper. Use the data Sita 78, Ram 92, Gita 35, Hari 64. Show the output. *[10 marks · Create]* *(links Unit 4)*

### Application
**Q15.** Maya runs a tea shop in Dharan and keeps her daily sales in a text file. She reports four problems: (a) her program `save.py` opens `sales.txt` with `w` every evening, and each morning only yesterday's sales are left; (b) her total program crashes with `ValueError: invalid literal for int() with base 10: '\n'`; (c) when she opens the file in mode `a+` and calls `read()`, she gets nothing; (d) on a day when the file was renamed, her program stops with a long red error and she does not understand it. Diagnose each problem, correct the code and justify your advice. *[10 marks · Evaluate]*

## Answers

### Before you start
1. `prices["tea"] = 25` adds the new key. Loop:

```python
# prices_loop.py - add an item to a dictionary and print every item
prices = {"momo": 180}
prices["tea"] = 25
for item, price in prices.items():
    print(item, price)
```

Output:

```text
momo 180
tea 25
```

2. A list is mutable: you can change, add or remove its elements. A tuple is immutable: once created, it cannot be changed. (Lists use `[ ]`, tuples use `( )`.)
3. The function and the result:

```python
# average_fn.py - average of a list, and a list comprehension
def average(nums):
    return sum(nums) / len(nums)

print(average([4, 5]))
print([str(n) for n in [4, 5]])
```

Output:

```text
4.5
['4', '5']
```

### 7.1 Opening a file, Writing Text, Closing files
1. `write()` puts the data in a buffer in memory, not straight onto the disk. The buffer is sent to the disk only by `flush()`, by `close()`, or when it is full. If the program crashes before that, the data still in the buffer is lost.
2. Mode `x` (exclusive create). If a file with that name already exists, `open()` raises `FileExistsError` and the old file is not touched. Mode `w` would empty the old file at once.
3. In `"C:\new\data.txt"`, `\n` is read as the newline escape sequence so the string does not hold the path the student meant, and Windows reports an invalid file name. Fixes: a raw string `r"C:\new\data.txt"`, double backslashes `"C:\\new\\data.txt"`, or forward slashes `"C:/new/data.txt"`. Also add `encoding="utf-8"`.

**Your turn:**

```python
# shopping.py - save a shopping list, one item per line
with open("shopping.txt", "w", encoding="utf-8") as f:
    f.write("rice\n")
    f.write("dal\n")
    f.write("oil\n")
print("List saved")
```

Output:

```text
List saved
```

Now `shopping.txt` contains:

```text
rice
dal
oil
```

### 7.2 Writing numbers to a file
1. A text file stores only characters, and `write()` accepts only a `str`. 250 is an `int`, so `write()` raises a `TypeError`. Correct versions: `f.write(str(250) + "\n")` or `f.write(f"{250}\n")`. (`print(250, file=f)` also works.)
2. One student per line, with the name and marks separated by commas (CSV), for example `Sita,78,92,65`. Each line is one record, so it is easy to read back with `split(",")`. A comma is safer than a space if a name contains a space, such as `Ram Bahadur`.
3. `'2026-11-27'`. With `[2026, 11, 27]`, `join()` raises `TypeError: sequence item 0: expected str instance, int found`, because every item must be a string. Convert first: `"-".join([str(n) for n in [2026, 11, 27]])`.

**Your turn:**

```python
# squares.py - save the squares of 1 to 5, one per line
with open("squares.txt", "w", encoding="utf-8") as f:
    for n in range(1, 6):
        f.write(str(n * n) + "\n")
print("Done")
```

Output:

```text
Done
```

Now `squares.txt` contains:

```text
1
4
9
16
25
```

### 7.3 Reading numbers from a file
1. The blank line is read as `'\n'`. `int('\n')` ignores the whitespace, finds nothing left, and raises `ValueError: invalid literal for int() with base 10: '\n'`, so the program stops. Fix: strip each line and skip it when it is empty: `line = line.strip()`, then `if line == "": continue`, and only then `int(line)`.
2. (a) `for line in f:`, because it reads one line at a time and never holds the whole 2 GB file in memory; `read()` or `readlines()` would try to load all of it. (b) `f.read().split()`, because there is only one line to read, and `split()` cuts it into the separate numbers.
3. `'hmandu\n'`. `read(3)` took `'Kat'` and moved the pointer to position 3. `readline()` returns the rest of the current line, from the pointer up to and including `\n`.

**Your turn:**

```python
# prices_total.py - add up comma-separated prices
with open("prices.txt", encoding="utf-8") as f:
    line = f.read().strip()
parts = line.split(",")
total = 0
for p in parts:
    total = total + float(p)
print(f"Total: Rs {total:.2f}")
```

Output:

```text
Total: Rs 405.75
```

Check: 180 + 120.50 + 45.25 + 60 = 405.75.

### 7.4 Appending data
1. Opening a file with `w` empties it immediately. On Tuesday, the program opened `expenses.txt` with `w`, so Monday's lines were deleted before Tuesday's were written. Fix: open the file with `"a"` instead of `"w"`; new lines are then added at the end and old lines are kept. (Monday's data cannot be recovered unless there is a backup.)
2. (a) `a`: each day's names are added at the end and earlier days are kept. (b) `w`: the old report must be replaced completely each night. (c) `x`: it creates the file if it is missing and raises `FileExistsError` if it exists, so the file is never overwritten.
3. An item name may contain a space, such as `bus fare`. With a space separator, `"bus fare 25.00".split()` gives three parts, and the program cannot tell where the name ends. A comma does not appear in the names, so `split(",")` always gives exactly two parts.

**Your turn:**

```python
# attendance.py - append names to a log, then count them
def mark_present(name):
    with open("attendance.txt", "a", encoding="utf-8") as f:
        f.write(name + "\n")

mark_present("Sita")
mark_present("Ram")
mark_present("Gita")

with open("attendance.txt", encoding="utf-8") as f:
    names = f.readlines()
print(len(names), "names in the file")
```

Output:

```text
3 names in the file
```

Now `attendance.txt` contains:

```text
Sita
Ram
Gita
```

If the program is run a second time, mode `a` keeps the first three names and adds three more, so it prints `6 names in the file`.

### 7.5 seek() function
1. After `write()`, the file pointer is at the end of what was written, which is the end of the file. `read()` reads from the pointer to EOF, which is nothing, so it returns `''`. Fix: call `f.seek(0)` before `read()` to move the pointer back to the start.
2. In text mode, a nonzero move counted from the end (or from the current position) is not allowed, so Python raises `io.UnsupportedOperation: can't do nonzero end-relative seeks`. Binary mode (`"rb"`) allows it.
3. `Rs 900` has 6 characters and `Rs 1500` has 7. `r+` overwrites only the first 6, so the file holds `Rs 9000`, which is wrong. The program should open the file with `w` to replace it completely, or call `f.truncate()` after writing to cut off the leftover character.

**Your turn:**

The file `city.txt` contains:

```text
Kathmandu
Pokhara
```

```python
# city.py - predict, then check: tell() and seek() with a saved position
with open("city.txt", encoding="utf-8") as f:
    print(repr(f.read(4)))
    print(f.tell())
    print(repr(f.readline()))
    pos = f.tell()                 # the start of line 2
    print(repr(f.readline()))
    f.seek(0, 2)                   # the end of the file
    print(repr(f.read()))
    f.seek(pos)                    # back to the start of line 2
    print(repr(f.readline()))
```

Output:

```text
'Kath'
4
'mandu\n'
'Pokhara\n'
''
'Pokhara\n'
```

`read(4)` stops inside line 1, so `tell()` is 4 everywhere. `readline()` returns the rest of line 1, `'mandu\n'`. Then `pos` holds the start of line 2: 10 on Linux/macOS (`Kathmandu` plus a 1-byte line ending) but 11 on Windows (2-byte line ending). `seek(0, 2)` would return 18 on Linux/macOS and 20 on Windows. None of these numbers is printed, and `seek(pos)` uses the value `tell()` gave, so the output is the same on every system. Typing `f.seek(10)` instead would be wrong on Windows: it lands between `\r` and `\n`, and `readline()` returns just `'\n'`.

### Practice questions
**Q1.** A text file stores characters in lines that a person can read in a simple editor, for example `marks.txt` or `notes.py`. A binary file stores raw bytes that only a suitable program understands, for example `photo.jpg` or `song.mp3`. In Python a text file is read as `str` (mode `r`), a binary file as `bytes` (mode `rb`).

**Q2.** Mode `w` truncates (empties) the existing file as soon as it is opened, so its old contents are lost, and writing starts from the beginning. Mode `a` keeps the old contents and puts the pointer at the end, so every write is added after the existing data. Both create the file if it does not exist.

**Q3.** Closing saves the data still waiting in the buffer to the disk, releases the file so that other programs can use it, and frees operating-system resources. Statement: `with open("data.txt", "w", encoding="utf-8") as f:`; the file is closed automatically when the indented block ends.

**Q4.** The shell shows `13`. `write()` returns the number of characters it wrote: `Fee: Rs 4500` has 12 characters, plus 1 for `\n`, so 13. (In a script, the number is not shown unless it is printed.)

**Q5.** `readline()` reads and returns **one** line as a string, including its `\n`, and returns `''` at the end of the file. `readlines()` reads **all** remaining lines and returns them as a list of strings, each with its `\n`, for example `['Momo\n', 'Thukpa\n']`.

**Q6.** `tell()` returns the current position of the file pointer; `seek()` moves the pointer. `f.seek(0)` moves it to the start of the file, for example to read a file again; `f.seek(0, 2)` moves it to the end, for example to add data or to find the file's size, and returns the new position.

**Q7.** `write()` accepts only strings, but `total` is a number (`int`), so Python raises a `TypeError`. Correct line: `f.write(str(total) + "\n")` (or `f.write(f"{total}\n")`).

**Q8.** Marking points:

- `r`: read only; file must exist, else `FileNotFoundError`; pointer at start; the default (1)
- `w`: write only; existing file truncated (emptied); missing file created (1)
- `a`: append; existing contents kept, every write at the end; missing file created (1)
- `x`: exclusive create; error `FileExistsError` if the file exists; otherwise created (0.5)
- `r+`, `w+`, `a+`: read and write; `r+` needs an existing file and keeps it, `w+` truncates or creates, `a+` keeps or creates and writes at the end (1)
- A table or clear statement of the pointer's start position, and `b` for binary files (0.5)

Model answer: The mode is the second argument of `open()`, for example `open("data.txt", "a", encoding="utf-8")`. It decides whether the file is read or written and what happens to its old contents. The **file pointer** is the position where the next read or write happens.

| Mode | Purpose | File exists | File does not exist | Pointer starts at |
|---|---|---|---|---|
| `r` | read only (default) | opened | `FileNotFoundError` | start |
| `w` | write only | truncated (emptied) | created | start |
| `a` | append only | kept | created | end; all writes at the end |
| `x` | create only | `FileExistsError` | created | start |
| `r+` | read and write | kept | `FileNotFoundError` | start |
| `w+` | write and read | truncated | created | start |
| `a+` | append and read | kept | created | end; all writes at the end |

`w` is used for a fresh report, `a` for logs that grow, and `x` when an existing file must never be overwritten. The `+` modes are needed when a program must both read and write the same file. For example, `r+` updates a counter in place, and `w+` writes data and then reads it back after `seek(0)`. Adding `b` (as in `rb` or `wb`) opens a binary file, which is read and written as bytes instead of text.

**Q9.** Marking points:

- Opens the file with `w` (or `with ... "w"`) and writes each number converted with `str()` plus `"\n"` (1.5)
- Reopens with `r` and converts each line with `int()` (1.5)
- Correct sum and average calculation (1)
- Correct output: sum 55, average 5.5 (1)

Model answer:

```python
# numbers_1_to_10.py - write 1 to 10, then read them back
with open("numbers.txt", "w", encoding="utf-8") as f:
    for n in range(1, 11):
        f.write(str(n) + "\n")          # a file holds text, so convert

numbers = []
with open("numbers.txt", encoding="utf-8") as f:
    for line in f:
        numbers.append(int(line))       # convert the text back to int

total = sum(numbers)
print("Sum:", total)
print("Average:", total / len(numbers))
```

Output:

```text
Sum: 55
Average: 5.5
```

The first `with` block creates `numbers.txt` with ten lines, `1` to `10`. A text file holds only characters, so each number is converted with `str()` and followed by `\n` to start a new line. The second block reads it line by line; `int()` converts each line, ignoring its `\n`. `sum()` gives 55 and 55 / 10 = 5.5. Both files are closed automatically by `with`.

**Q10.** Marking points:

- `tell()` returns the current position of the file pointer, counted from 0 at the start (1)
- `seek(offset, whence)` moves the pointer and returns the new position; whence 0 start, 1 current, 2 end (1.5)
- Example: re-reading after writing with `w+` and `seek(0)`, or two passes over a file (1)
- Text-mode rule: only `seek(0)`, `seek(0, 2)`/`seek(0, 1)` and positions from `tell()`; nonzero relative seeks raise `io.UnsupportedOperation`; binary mode allows all (1)
- Reason: text-mode positions are opaque numbers based on bytes, not characters; a UTF-8 character can take several bytes (and a Windows line ending 2) (0.5)

Model answer: Every open file has a **file pointer**, the position where the next read or write happens. `f.tell()` returns this position, counted from 0 at the start. `f.seek(offset, whence)` moves the pointer and returns the new position. `whence` says where to count from: 0 for the start (the default), 1 for the current position and 2 for the end.

The most common use is re-reading. After writing in `w+` mode, the pointer is at the end, so `read()` returns `''`. Calling `f.seek(0)` moves it to the start, and `read()` then returns everything:

```python
>>> f = open("note.txt", "w+", encoding="utf-8")
>>> f.write("Exam on Friday")
14
>>> f.tell()
14
>>> f.seek(0)
0
>>> f.read()
'Exam on Friday'
>>> f.close()
```

Similarly, `f.seek(0, 2)` jumps to the end, and a program can read a file twice (for example, find the average, then list marks above it) by calling `seek(0)` between the two loops.

In text mode, Python allows only `seek(0)`, `seek(0, 1)`, `seek(0, 2)` and `seek(n)` with a position `n` that `tell()` returned. A call such as `f.seek(-7, 2)` raises `io.UnsupportedOperation: can't do nonzero end-relative seeks`. The reason is that text-mode positions are opaque numbers based on bytes, not characters: in UTF-8 one character can take several bytes (न takes 3), and on Windows a line ending takes 2 bytes. The only safe positions are 0, the end, and values returned by `tell()`. Seeking into the middle of such a character gives a `UnicodeDecodeError`. In binary mode (`"rb"`) any offset and `whence` are allowed, because the program works with bytes directly.

**Q11.** Marking points:

- Function with a parameter and a docstring or clear name; returns a list (1)
- `try`/`except FileNotFoundError` returning `[]` (1.5)
- Loop over lines with `strip()` and skipping blank lines (1.5)
- `int()` conversion, a correct call and output (1)

Model answer: The file `data.txt` contains:

```text
12

30
8
```

```python
# read_numbers.py - read integers safely from a file
def read_numbers(filename):
    """Return a list of the integers in filename, one per line."""
    numbers = []
    try:
        with open(filename, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "":          # skip blank lines
                    continue
                numbers.append(int(line))
    except FileNotFoundError:
        return []                       # no file: no numbers
    return numbers

print(read_numbers("data.txt"))
print(read_numbers("missing.txt"))
```

Output:

```text
[12, 30, 8]
[]
```

The function opens the file inside `try`. Each line is stripped of its `\n`; an empty line is skipped with `continue`, so `int()` never sees `''`. If the file does not exist, `open()` raises `FileNotFoundError`, the `except` block runs and the function returns an empty list instead of stopping the program. The caller can then check `len(numbers) == 0` and show a message.

**Q12.** Marking points:

- Writing: loop over `items()`, one `name,phone` line per entry with `\n`, mode `w` (2)
- Reading: loop over lines, `strip()`, `split(",")` into two variables (1.5)
- Building the new dictionary and printing it, correct output (1.5)

Model answer:

```python
# contacts.py - save a dictionary to a file and load it back
contacts = {"Sita": "9841000001", "Ram": "9801000002"}

with open("contacts.txt", "w", encoding="utf-8") as f:
    for name, phone in contacts.items():
        f.write(f"{name},{phone}\n")

loaded = {}
with open("contacts.txt", encoding="utf-8") as f:
    for line in f:
        name, phone = line.strip().split(",")
        loaded[name] = phone

print(loaded)
```

Output:

```text
{'Sita': '9841000001', 'Ram': '9801000002'}
```

Now `contacts.txt` contains:

```text
Sita,9841000001
Ram,9801000002
```

Each dictionary entry becomes one CSV record. Phone numbers are kept as strings, because they are labels, not quantities to calculate with. When reading, `strip()` removes the `\n`, `split(",")` gives a list of two strings, and unpacking puts them into `name` and `phone`, which become a key and a value of the new dictionary.

**Q13.** Marking points:

- `open(name, mode, encoding="utf-8")` returns a file object; meaning of `w` and `a`; `encoding` (2)
- `write()`: writes a string, adds no newline, returns the number of characters (1.5)
- `writelines()`: writes a list of strings, adds no newlines; `print(..., file=f)` adds spaces and a newline (1.5)
- `close()`: buffer, saving data, releasing the file; `flush()` (2)
- `with` statement: closes automatically, even after an error (1.5)
- Correct program and file contents (1.5)

Model answer: To work with a file, a program first calls `open()`, for example `f = open("notice.txt", "w", encoding="utf-8")`. It connects the program to the file and returns a **file object** `f`. The mode `"w"` opens the file for writing: a missing file is created and an existing file is emptied. Mode `"a"` would add to the end instead. The `encoding="utf-8"` argument fixes how characters become bytes, so that Nepali and English text are stored the same way on every computer.

There are three ways to write text. `f.write(s)` writes the string `s` exactly as it is. It adds no newline, so we must put `\n` at the end ourselves, and it returns the number of characters written. `f.writelines(lst)` writes every string in a list one after another, also without adding newlines. `print(value1, value2, file=f)` works like normal `print()` but sends its output to the file, so it adds spaces between the values and a newline at the end, and it converts numbers itself.

Written data does not go straight to the disk. It first waits in a **buffer**, a small area of memory, because writing to the disk in large pieces is faster. `f.flush()` sends the buffer to the disk; `f.close()` flushes the buffer, releases the file so that other programs can use it, and frees resources. If a program crashes before `close()`, buffered data can be lost, and a closed file object cannot be used again (`ValueError: I/O operation on closed file.`).

The `with` statement solves the problem of forgetting `close()`. `with open(...) as f:` runs the indented block and then closes the file automatically, even if an error happens inside the block. It is the recommended way.

```python
# notice3.py - a three-line notice using write, writelines and print
lines = ["Library closed on Saturday.\n"]
with open("notice3.txt", "w", encoding="utf-8") as f:
    f.write("NOTICE\n")
    f.writelines(lines)
    print("Office:", "Room 101", file=f)
print(f.closed)
```

Output:

```text
True
```

Now `notice3.txt` contains:

```text
NOTICE
Library closed on Saturday.
Office: Room 101
```

`True` shows that the `with` statement closed the file. Each tool produced one line: `write()` the heading, `writelines()` the rule, and `print(..., file=f)` the office line.

**Q14.** Marking points:

- Writing the four records with mode `w`, one `name mark` line each, numbers converted (2)
- Reading with a loop, `split()` and `int()` (2)
- Correct `if`-`elif`-`else` grade ladder (2)
- Average and topper calculated correctly (2)
- Correct, neat output (2)

Model answer:

```python
# class_grades.py - save marks, read them back, grade and summarise
def grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    else:
        return "F"

students = [("Sita", 78), ("Ram", 92), ("Gita", 35), ("Hari", 64)]

# (a) save one student per line
with open("class.txt", "w", encoding="utf-8") as f:
    for name, mark in students:
        f.write(f"{name} {mark}\n")

# (b) read the file back into a dictionary
marks = {}
with open("class.txt", encoding="utf-8") as f:
    for line in f:
        name, mark = line.split()
        marks[name] = int(mark)

# (c) grade of each student
for name, mark in marks.items():
    print(name, mark, grade(mark))

# (d) class average and topper
average = sum(marks.values()) / len(marks)
topper = max(marks, key=marks.get)
print(f"Class average: {average:.2f}")
print("Topper:", topper, marks[topper])
```

Output:

```text
Sita 78 B
Ram 92 A
Gita 35 F
Hari 64 B
Class average: 67.25
Topper: Ram 92
```

Now `class.txt` contains:

```text
Sita 78
Ram 92
Gita 35
Hari 64
```

Explanation: the data is kept as a list of tuples (Unit 6), and part (a) writes each tuple as one line, converting the mark into text inside the f-string. Mode `w` means each run makes a fresh file. Part (b) reads the file line by line; `split()` cuts `"Sita 78\n"` into `"Sita"` and `"78"` (and drops the newline), and `int()` turns the mark back into a number. The function `grade()` uses an `if`-`elif`-`else` ladder (Unit 4): the conditions are checked from the highest limit down, so 78 fails `>= 80` and gets B. The average is (78 + 92 + 35 + 64) / 4 = 269 / 4 = 67.25, and `max()` with `key=marks.get` returns the name with the highest mark, Ram.

**Q15.** Marking points:

- (a) `w` truncates the file on every open; use `a` to append; each record ends with `\n` (2.5)
- (b) a blank line gives `int('\n')`; strip and skip empty lines (2.5)
- (c) `a+` starts with the pointer at the end, so `read()` gives `''`; call `seek(0)` first (2.5)
- (d) `FileNotFoundError` traceback; explain it and handle it with `try`/`except FileNotFoundError` and a clear message (2.5)

Model answer: (a) Mode `w` truncates (empties) an existing file the moment it is opened. So every evening `save.py` deleted all earlier sales before writing the new day's sales. That is why only yesterday's data was left. The fix is to open the file with mode `a`, which keeps the old contents and writes at the end. Every record must end with `"\n"`, or the next day's record will be glued to it:

```python
with open("sales.txt", "a", encoding="utf-8") as f:
    f.write(f"{amount}\n")
```

The lost days cannot be recovered, so I would also advise her to keep a backup copy of the file.

(b) The message shows that `int()` received `'\n'`, a blank line. A blank line usually appears when someone presses Enter twice while editing the file. `int()` ignores whitespace, finds nothing left and raises a `ValueError`. The fix is to strip each line and skip empty ones before converting:

```python
total = 0
with open("sales.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        total = total + int(line)
```

(c) In mode `a+`, the file pointer starts at the end of the file, so `read()` reads from the end and returns `''`. She must move the pointer to the start first with `f.seek(0)`, and then `read()` returns the whole file. If she only needs to read, mode `r` is simpler and safer.

(d) The "long red error" is a traceback. Its last line, `FileNotFoundError: [Errno 2] No such file or directory: 'sales.txt'`, says that the file was not found under that name in the current folder. A traceback is Python's report of an unhandled exception. The program should handle this case with `try`/`except`, so that it prints a clear message instead of stopping:

```python
try:
    with open("sales.txt", encoding="utf-8") as f:
        data = f.read()
except FileNotFoundError:
    print("sales.txt was not found. Was it renamed or moved?")
```

These changes make the program correct (`a`), robust against untidy data (strip and skip), able to read in `a+` mode (`seek(0)`) and friendly when the file is missing (`try`/`except`). Together they make the program safe for daily use in the shop.

## Further reading
- Allen Downey, *Think Python* (Green Tea Press): the chapter "Files", on reading and writing text files, file names and paths, and catching exceptions.
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the chapter "Strings and Text Files", on writing and reading text files and numbers in files.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the chapter on file handling, covering opening, reading, writing, appending and `seek()`.
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the chapter on files and input/output.
- The official Python Tutorial at docs.python.org, section 7.2 "Reading and Writing Files", and the Library Reference for `open()` and the `io` module.
