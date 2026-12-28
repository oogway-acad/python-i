# Unit 7: Files — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 7.1a Files, paths and the working folder | 60 min | Medium | "where is my file?" (IDLE vs terminal) | Predict where a file will go |
| 7.1b open(), modes, write() and with | 60 min | Medium | `write()` adds no newline; `w` empties at once | Lab notice with three tools |
| 7.2 Writing numbers to a file | 60 min | Easy | `f.write(4200)` TypeError; forgetting `\n` | Save marks with a function |
| 7.3a Reading tools and the blank-line bug | 60 min | Medium | `int('\n')` crash; strip before compare | Statistics from marks.txt |
| 7.3b split(), records and missing files | 60 min | Medium | `"78" + "92"` joins; two causes of FileNotFoundError | `read_numbers(filename)` |
| 7.4 Appending data | 60 min | Easy | `a` adds no newline; records glued together | Expense log and report |
| 7.5 seek() and tell() | 120 min | Hard | typing a position instead of saving `tell()` | Pocket-money diary |

**Needs from before:** Unit 2 (strings, `\n`, `str()`, `int()`, `float()`, f-strings), Unit 4 (loops, `continue`), Unit 5 (functions, lists, `sum()`/`max()`/`min()`), Unit 6 (tuple unpacking, dictionaries). **Sets up:** the end of the course; later study of `csv`, `json`, `pathlib`, full exceptions and `sqlite3`.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1a Files, paths and the working folder

*60 min · Session 1 · Medium*

::: keyidea
A file keeps data after the program ends. A relative path such as `marks.txt` is looked for in the **current working folder**: where Python is standing, not always where the script is.
:::

**Open with.** Hari's momo shop: every evening his program adds up the sales, and every number disappears when it closes. Variables live in RAM, which empties when the program ends. Show Figure 7.1. Open a `.jpg` in Notepad live: a binary file looks like rubbish.

**Board example.** Text vs binary table (characters, `str`, mode `t` · raw bytes, `bytes`, mode `b`). Line endings: 1 byte (`\n`) on Linux/macOS, 2 bytes (`\r\n`) on Windows. Then run `where.py` (`os.getcwd()`, `os.path.abspath("marks.txt")`) with F5 in IDLE, and again with `py unit7\where.py` from the home folder. Compare. Finish at `>>>`: `print("C:\new\notes.txt")` vs `print(r"C:\new\notes.txt")`.

**Ask the class.**

1. "You run a script from a Command Prompt in `C:\Users\Ram`. Where does Python look for `marks.txt`?" → **in `C:\Users\Ram`**. "Next to the script" means they have not met the working folder.
2. "Is `song.mp3` a text or a binary file?" → **binary**. "Text" means they judge by the name, not the contents.
3. "Give two safe ways to write `C:\Users\Sita\marks.txt`." → **`r"C:\Users\Sita\marks.txt"`, doubled backslashes, or forward slashes**. A plain string hides escape sequences (Unit 2).

::: misconception
"My file is next to my script, so Python will find it." F5 in IDLE moves Python into the script's folder; a terminal stays where its prompt is. Say: "Python looks where it is *standing*." Check with `os.getcwd()`.
:::

**Check before moving on.** "Write `C:\new\data.txt` safely as a Python string." (`r"C:\new\data.txt"`)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Pair task "Where will the file go?": F5 in IDLE; terminal after `cd unit7`; terminal from the home folder. Predict the folder, then test it. *Rubric: correct prediction (1 each), test result recorded (1 each).*
- **Stretch:** 7.1 check item 3: explain the error in `open("C:\new\data.txt", "w")` and give two fixes.

**Use.** Notes 7.1 (File paths), Figure 7.1 · Exam: Q1.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1b open(), modes, write() and with

*60 min · Session 2 · Medium*

::: keyidea
Open with `with open(name, mode, encoding="utf-8") as f:`. `write()` writes exactly what you give it (add `\n` yourself), and `with` closes the file so the buffer reaches the disk.
:::

**Open with.** Type the `notice.txt` session at `>>>`: each `write()` shows a number (24, then 20), the characters written. Open the file in Notepad. Then try mode `x` on it: `FileExistsError`.

**Board example.** The modes table, focusing on `r`, `w`, `a`, `x`. Buffer demo: `f.write("Momo Rs 180")` → `os.path.getsize` gives **0**; after `f.flush()` it gives **11**. Figures 7.2 and 7.3. Then run `lab_notice.py`: heading with `write()`, rules with `writelines()`, timing with `print(..., file=f)`.

**Ask the class.**

1. ConcepTest 1: the loop writes `str(m)` for `[78, 92, 65]` with `w`. File contents? → **`789265`**. "Three lines" means they think `write()` works like `print()`; "TypeError" means they missed that `str(m)` already made text.
2. "Difference between `w` and `x` when the file exists?" → **`w` empties it; `x` raises `FileExistsError`**.
3. "Why might written data be missing if the program crashes before `close()`?" → **it was still in the buffer**.

::: misconception
"Opening with `w` is safe; it just lets me write." `w` empties the file the moment `open()` runs, before any `write()`, and it does not go to the Recycle Bin. Make "Which mode, and what if the file exists?" a habit before every `open()`.
:::

**Check before moving on.** "Why must you write `encoding="utf-8"` for Nepali text?" (Windows with Python 3.14 or older uses cp1252, which cannot store it: `UnicodeEncodeError`.)

**Assign.**

- **Easy:** Practice Q2, Q3, Q4.
- **Core:** 7.1 "Your turn": `shopping.py` saves `rice`, `dal`, `oil` one per line and prints `List saved`; state the file's contents. *Rubric: `with` and `encoding` (1), mode `w` (1), `\n` after each item (1), contents stated (1).*
- **Stretch:** Practice Q13: a three-line notice using `write()`, `writelines()` and `print(..., file=f)`.

**Use.** Notes 7.1 (modes table, encoding, buffer, `with`), Figures 7.2, 7.3 · Exam: Q2, Q3, Q4, Q8, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2 Writing numbers to a file

*60 min · Session 3 · Easy*

::: keyidea
A text file holds only characters. Convert every number with `str()` or an f-string, and choose a format (one per line, spaces, commas) that the reading program will understand.
:::

**Open with.** Hari tries `f.write(4200)` live: `TypeError: write() argument must be str, not int`. Then `f.write(str(4200) + "\n")` returns 5. Show Figure 7.4: int → `str()` → add newline → `write()`.

**Board example.** Run `save_sales.py` (loop, `str(amount) + "\n"`) and open `sales.txt` in Notepad. At `>>>`: `",".join([str(m) for m in marks])` gives `'78,92,65'`; `",".join(marks)` gives a TypeError. Then `save_numbers(filename, numbers)` from "Saving test marks with a function", and `os.path.getsize("marks.txt")`.

**Ask the class.**

1. "`os.path.getsize("marks.txt")` for five two-digit marks on the lab PC?" → **20** (15 on Linux/macOS). "10" means they forgot the line ending is stored too.
2. "What does `"-".join(["2026", "11", "27"])` give?" → **`'2026-11-27'`**. With ints in the list, `join()` raises a TypeError.
3. "Which format for each student's name and three marks?" → **commas (CSV)**: rows of several fields.

::: misconception
"The file stores 78 as one number." It stores the characters `7` and `8` plus a line ending: 3 bytes, or 4 on Windows. Let the `getsize` result (20, not 15) surprise them, then ask why.
:::

**Check before moving on.** "Write the line that saves `total` on its own line." (`f.write(str(total) + "\n")`)

**Assign.**

- **Easy:** Practice Q7.
- **Core:** 7.2 "Your turn": `squares.py` saves the squares of 1 to 5, one per line, and prints `Done`; state the file. *Rubric: loop with `range(1, 6)` (1), `str()` conversion (1), newline each line (1), contents stated (1).*
- **Stretch:** 7.2 check items 2 and 3; then say how many bytes `squares.txt` is on the lab PC (17; 12 on Linux/macOS).

**Use.** Notes 7.2, Figure 7.4, format table · Exam: Q7, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.3a Reading tools and the blank-line bug

*60 min · Session 4 · Medium*

::: keyidea
Reading always gives **text**, and every read moves the pointer. Strip each line, skip blanks, then convert: **strip, skip, convert**.
:::

**Open with.** The four tools on `menu.txt`: `read()`, a second `read()` (`''`), `read(4)` then `readline()` (`'\n'`), `readlines()`. Students say each result to a neighbour before pressing Enter.

**Board example.** `show_menu.py` prints double blank lines: the line has `\n` and `print()` adds another. Fix with `strip()` (Figure 7.5). Then `marks_stats.py`: total 368, average 73.6, highest 92, lowest 45. Now press Enter twice at the end of `marks.txt`, rerun, and read the last line: `ValueError: invalid literal for int() with base 10: '\n'`. Type the `marks_fixed.py` fix.

**Ask the class.**

1. ConcepTest 3: the loop checks `if line == "": continue` before `int(line)` on `78`, blank, `92`. Output? → **ValueError on `'\n'`**. "170" means they think the blank line is `""`; let it win the first vote, then run the code. "78" means they think `continue` stops the loop.
2. "After `f.read(3)` on `Kathmandu\n`, what does `f.readline()` return?" → **`'hmandu\n'`**, the rest of the line.
3. "Tool for a 2 GB log file?" → **`for line in f:`**: one line at a time, little memory.

::: misconception
Students compare before stripping. Show `repr(line)` inside the loop so they *see* `'\n'` and `'  \n'`. A file saved as "UTF-8 with BOM" breaks the first line the same way (`'\ufeff78'`).
:::

**Check before moving on.** "What does `int("\n")` do, and why?" (ValueError: nothing is left after the whitespace)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q9: write 1 to 10 to `numbers.txt`, read back, print sum and average. *Rubric (5): write with `str()` and `"\n"` (1.5), read and `int()` (1.5), calculation (1), output 55 and 5.5 (1).*
- **Stretch:** 7.3 check item 1: explain and fix the `10`, blank, `20` file.

**Use.** Notes 7.3 (four reading tools, classic bug), Figure 7.5 · Exam: Q5, Q9, Q15(b).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.3b split(), records and missing files

*60 min · Session 5 · Medium*

::: keyidea
Split a line that holds several values, unpack and convert them, and use `try`/`except FileNotFoundError` when the file might be missing.
:::

**Open with.** At `>>>`: `"78" + "92"` gives `"7892"`, not 170. `read()` gives one string, such as `'78\n92\n65\n88\n45\n'`. Adding strings joins them, so always convert with `int()` or `float()` before you calculate.

**Board example.** `units_avg.py`: `f.read().split()` then `int()` each → average 116.25. Then "Finding the topper": `name, mark = line.split()`, store in a dictionary, `max(scores, key=scores.get)` → `Ram with 92`. Show `nested_read.py` (`Sita,78,92` → nested dictionary). Finally misspell a file name (`FileNotFoundError`), run `topper.py` from the wrong folder (same error), and fix with `safe_open.py` (Figure 7.6).

**Ask the class.**

1. "`"Sita,78".split(",")` gives?" → **`['Sita', '78']`**. If they expect `78` as a number, remind them: still text.
2. "Name two causes of FileNotFoundError." → **wrong file name; wrong working folder**. Only one answer means 7.1a did not stick.
3. "Why name the exception after `except`?" → **so other mistakes still show their normal traceback**.

::: misconception
"`readline()` and `readlines()` are the same." `readline()` returns **one** line as a string; `readlines()` returns **all** remaining lines as a list. Both keep the `\n`.
:::

**Check before moving on.** "Which `split()` for `180.00,120.50,45.25`?" (`split(",")`)

**Assign.**

- **Easy:** 7.3 "Your turn": `prices_total.py` prints `Total: Rs` and the total of `prices.txt`.
- **Core:** Practice Q11: `read_numbers(filename)` returns the integers, skips blank lines, and returns `[]` if the file is missing. *Rubric (5): strip and skip blanks (1.5), `int()` and list (1), `try`/`except FileNotFoundError` returns `[]` (1.5), call shown (1).*
- **Stretch:** Practice Q12: save the contacts dictionary as `name,phone` lines and read it back.

**Use.** Notes 7.3 (split, records, FileNotFoundError), Figure 7.6 · Exam: Q11, Q12, Q14, Q15(d).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.4 Appending data

*60 min · Session 6 · Easy*

::: keyidea
Use `a` to add records at the end and keep what is there. Use `w` only when you really mean "replace the whole file".
:::

**Open with.** Sita saves her expenses with `w` every evening. On Tuesday, Monday's expenses are gone. Where did Monday go? Picture: `w` throws the old page away; `a` puts the pen at the bottom; `x` refuses if a page is there.

**Board example.** Type the `log_w`/`log_a` session: after two writes, `log_w.txt` holds only `Day 2`; `log_a.txt` holds `Day 1`, `Day 2` (Figure 7.7). Then "Sita's expense log": run `expense_add.py` four times, then `expense_report.py` → momo Rs 330.00, total Rs 440.50. Show `copy_file.py` (two files in one `with`).

**Ask the class.**

1. ConcepTest 2: `log.txt` holds `Day 1`; write `Day 2` with `w`, then `Day 3` with `a`. Contents? → **`Day 2`, `Day 3`**. "All three" means they think `w` adds like `a`; "only `Day 3`" means they think `a` also empties. Follow-up: which mode refuses to touch the file? (`x`)
2. "Why a comma and not a space in the expense log?" → **item names such as `bus fare` contain spaces**.
3. "Can `a` insert a line in the middle?" → **no; every write goes to the end, even after `seek()`**.

::: misconception
"Mode `a` adds a new line for me." It only moves the pointer to the end. Live trap: add a line in Notepad **without** a final Enter, add one more expense, run the report: `momo,180.00bus fare,25.00`-style gluing and a `too many values to unpack` error.
:::

**Check before moving on.** "Which mode for a daily attendance log, and why?" (`a`: keep old records, add new ones at the end)

**Assign.**

- **Easy:** Practice Q2; 7.4 check item 2.
- **Core:** 7.4 "Your turn": `mark_present(name)` appends to `attendance.txt`; call it for three names, count the names, and run it twice. *Rubric: mode `a` (1), newline per name (1), count correct (1), run-twice answer explained (1).*
- **Stretch:** Practice Q15(a): diagnose and fix Maya's `save.py`.

**Use.** Notes 7.4, Figure 7.7, `w`/`a`/`x` table · Exam: Q2, Q8, Q15(a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.5 seek() and tell()

*120 min · Sessions 7–8 · Hard*

::: keyidea
`tell()` says where the pointer is; `seek(offset, whence)` moves it. In text mode use only `seek(0)`, `seek(0, 2)` or a position you saved from `tell()`.
:::

**Open with.** `w+`: write two tasks, call `read()`, get `''`. The pointer is at the end. `seek(0)` and `read()` again (Figure 7.8). `tell()` is a cloakroom ticket: hand it back, never do sums with it.

**Board example.** `positions.py` with `print(pos)`: lab PCs show **6**, not 5. `seek(-7, 2)` in text mode → `io.UnsupportedOperation`; `roll.bin` in binary allows `seek(-3, 2)` → `b'042'`. `Namaste नमस्ते`: `write()` returns 14, `tell()` 26, `seek(9)` → UnicodeDecodeError. Then `counter.py` (`r+`, `seek(0)`, `truncate()`) and `above_average.py`: delete `f.seek(0)` and pass 2 runs zero times.

**Ask the class.**

1. ConcepTest 4: on a lab Windows PC, `tell()` after one `readline()` of `menu.txt`? → **6** (5 on Linux/macOS). "4" counts only letters; "1" thinks `tell()` counts lines.
2. "`visits.txt` holds `100`; `r+` writes `"7"` at 0. Contents?" → **`700`**. `r+` only overwrites under the pointer.
3. "`f.seek(-10, 2)` with mode `r`?" → **error; binary mode (`rb`) allows it**.

::: misconception
"The notes are wrong!" when lab numbers differ. The notes give both values. Typing `seek(5)` on Windows lands between `\r` and `\n`; `readline()` gives `'\n'`. Save `pos = f.tell()` instead.
:::

**In-class activity (23 min, pairs).** "File bug hunt", Session 8: six cards (wrong working folder, `789265`, blank line, glued record, cp1252 `UnicodeEncodeError`, `seek(5)`); write cause and fix for each, about 3 min per card.

**Check before moving on.** "`Rs 1500`, `r+` writes `Rs 900` at 0: result?" (`Rs 9000`; use `truncate()` or `w`)

**Assign.**

- **Easy:** Practice Q6; 7.5 "Your turn" (`city.py`).
- **Core:** Pocket-money diary (`diary.py`). *Rubric (10): appended (2), report skips blanks (2), two-pass `seek(0)` (2), FileNotFoundError (1), backup (1), Nepali item (1), explanation (1).*
- **Stretch:** Practice Q15 in full (Maya's tea shop).

**Use.** Notes 7.5, Figure 7.8 · Interactive: The file pointer: read, write, seek, tell · Exam: Q6, Q10, Q15.
