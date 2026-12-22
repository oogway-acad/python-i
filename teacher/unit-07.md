# Unit 7: Files — Teacher Guide

## At a glance
**Hours:** 8 (eight 60-minute sessions). Sessions 1-7 run in the computer lab, one student per machine if possible. Session 8 can run in a classroom with a projector. If the lab is not free for Session 1, teach it with the projector and have students run `where.py` at the start of Session 2. This is the last unit, so Session 8 also closes the course.

**Learning objectives**
1. Explain text vs binary files, and relative vs absolute paths.
2. Open a file with the right mode and `encoding="utf-8"`, write with `write()`, `writelines()` and `print(..., file=f)`, and close it with `with`.
3. Write numbers to a file: one per line, or with spaces or commas.
4. Read numbers back, convert them with `int()`/`float()`, and find the sum, average, maximum and minimum.
5. Find and fix a blank line that breaks `int()`, and handle a missing file with `try`/`except FileNotFoundError`.
6. Choose between `w`, `a` and `x`, and justify the choice.
7. Use `seek()` and `tell()`, and build small programs (marks file, expense log, file copier).

**Hardest ideas**
- **"Where is my file?"** A relative path is looked for in the *current working folder*, not always next to the script (7.1, "File paths").
- **What opening does.** `w` empties the file at the moment it opens. `a` only moves the pointer to the end. Neither one adds a newline (7.1 and 7.4 misconceptions).
- **Positions are not character counts.** On Windows each line ending takes 2 bytes, and a Nepali letter takes 3. In text mode `tell()` is a marker to give back to `seek()`. Students should not do sums with it (7.5).

### Pre-lab checklist (do it a few days before Session 1, on one lab PC)
- [ ] **Where do students save?** Pick one folder per student, for example `D:\students\<roll no>\unit7`. Check that a normal student account can create files there. `C:\Program Files` is not writable. Do the machines **reset on restart** (freeze software)? If yes, files from one session are gone by the next. Plan to use pen drives or a network folder, and keep a copy of `make_unit7_files.py` (below) for each session.
- [ ] **File extensions in Explorer.** In File Explorer, turn on *View → Show → File name extensions* (Windows 11) or tick *File name extensions* on the View tab (Windows 10). Without this, a student who renames "New Text Document.txt" to `marks.txt` gets `marks.txt.txt`. Ask lab staff whether the setting stays after a restart.
- [ ] **Notepad.** Save a test file. In the Save dialog, *Encoding* should be **UTF-8**, not "UTF-8 with BOM" or "ANSI". (A BOM makes the first line `'\ufeff78'`, and `int()` refuses it.) Windows 11 Notepad keeps unsaved tabs after it closes, so tell students to press **Ctrl+S** every time.
- [ ] **Python version.** In a Command Prompt, run `py --version`. Then run `py -c "import locale; print(locale.getpreferredencoding())"`. If it prints `cp1252`, Python 3.14 or older is installed, and leaving out `encoding=` breaks Nepali text: the Session 2 demo will fail as planned. If it prints `UTF-8` or `cp65001` (Python 3.15+, or Windows' "Beta: Use Unicode UTF-8" switch is on), the error will not appear. Show it on the projector with `encoding="cp1252"` typed in, as below. The notes' tracebacks come from 3.12. On 3.13+ they show extra lines, but the last line is the same.
- [ ] **IDLE is installed**, and Nepali text displays in the IDLE Shell. Copy `राम` from the notes PDF and paste it into `print("राम")`. Decide how students will type Nepali: copy-paste from the notes, or a Nepali keyboard added in Windows settings.
- [ ] **Data files.** The notes read files that "a person typed". Run this once in each student folder, or put the files on the shared drive. Students make `marks.txt` themselves in 7.2. For `copy_photo.py`, add any small picture named `logo.png`; the byte count printed will differ from the notes' 2048.

```python
# make_unit7_files.py - create the data files that Unit 7 reads
files = {
    "menu.txt": "Momo\nChowmein\nThukpa\n",
    "marks2.txt": "78\n92\n\n65\n88\n",
    "units.txt": "112 98 130 125\n",
    "results.txt": "Sita 78\nRam 92\nGita 65\nHari 88\n",
    "subjects.txt": "Sita,78,92\nRam,85,74\n",
    "visits.txt": "99\n",
    "city.txt": "Kathmandu\nPokhara\n",
}
for name, text in files.items():
    with open(name, "w", encoding="utf-8") as f:
        f.write(text)
    print("made", name)
```
It prints `made menu.txt` and so on, one line per file. (Run on Python 3.12.)

**Language tip:** keep these plain meanings on the board all week. *Working folder = the folder Python is standing in.* *Path = the address of a file.* *Mode = what you want to do with the file.* *Pointer = the place where the next read or write happens.* *Truncate = empty the file.* *Encoding = the rule from letters to bytes.*

## Session plan

### Session 1 (60 min, lab): Files, line endings, paths and the working folder (7.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "Before you start" check Q1-Q3 | Before you start |
| 5-10 | Hook: Hari's momo shop loses its numbers; Figure 7.1 | The big picture |
| 10-18 | Mini-lecture: file, text vs binary (open a `.jpg` in Notepad live), byte; line endings take 1 byte on Linux/macOS and 2 on Windows | 7.1 |
| 18-32 | Everyone makes the `unit7` folder and saves `where.py` (below) there. Run it with **F5** in IDLE. Then open a Command Prompt, stay in the home folder, and run `py unit7\where.py` (with your lab's path). Compare the two outputs | 7.1 File paths |
| 32-40 | Pair task "Where will the file go?": three scenarios on the board (F5 in IDLE; terminal after `cd unit7`; terminal from the home folder). Pairs predict the folder, then test it | 7.1 |
| 40-47 | Raw strings at `>>>`: `print("C:\new\notes.txt")`; the three safe ways; check Q3 | 7.1 |
| 47-55 | Students make `menu.txt` in Notepad (press Enter after `Thukpa`) and check in Explorer that it is not `menu.txt.txt` | 7.3 (file used later) |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): open(), modes, write(), close, with, encoding (7.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "You ran `stats.py` from a Command Prompt and got FileNotFoundError, but F5 works. Why?" | 7.1 |
| 5-14 | Mini-lecture: `open()`, file object, the modes table (focus on `r`, `w`, `a`, `x`), file pointer | 7.1 modes table |
| 14-24 | Students press F5 on any saved script first, so the Shell is in their folder. Then they type the `notice.txt` session, open the file in Notepad, and try mode `x` to get FileExistsError | 7.1 Writing text |
| 24-31 | ConcepTest 1 (the newline): vote, pairs, re-vote, then test it | 7.1 misconception 1 |
| 31-38 | Buffer demo with `os.path.getsize`; Figure 7.2; `with`; Figure 7.3 | 7.1 Closing a file |
| 38-48 | Worked example "Writing the lab notice with three tools", then the 7.1 "Your turn" (`shopping.py`) | 7.1 |
| 48-55 | Encoding demo on the projector (`nepali.py`, below); students save their own name in Devanagari with `encoding="utf-8"` and open it in Notepad | 7.1 The encoding argument |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Writing numbers (7.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.1 check Q2 (which mode keeps an old report safe?) | 7.1 |
| 5-12 | `f.write(4200)` TypeError live; Figure 7.4 | 7.2 |
| 12-22 | Students type and run `save_sales.py`, then open `sales.txt` in Notepad | 7.2 One number per line |
| 22-30 | `join()` at `>>>`, including the `join(marks)` TypeError; `save_prices.py` | 7.2 Several numbers |
| 30-42 | Worked example "Saving test marks with a function". Then everyone runs the `getsize` check: the lab PCs print **20**, not 15. Ask why (the misconception box explains it) | 7.2 misconception |
| 42-52 | 7.2 "Your turn" (`squares.py`); fast students do check Q2 and Q3 | 7.2 |
| 52-55 | Run `save_sales.py` again and ask: "Where did yesterday's numbers go?" Introduce the habit: **use `w` only when you mean "replace"** | 7.1 misconception 2 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Reading tools and the blank-line bug (7.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.2 check Q1 | 7.2 |
| 5-17 | The four reading tools on `menu.txt`: students say each result to a neighbour **before** pressing Enter | 7.3 The four reading tools |
| 17-22 | `show_menu.py` (double blank lines), then `strip()`; Figure 7.5 | 7.3 strip() and split() |
| 22-32 | Worked example "Statistics from marks.txt" | 7.3 |
| 32-40 | Make the bug yourself: open `marks.txt` in Notepad, press Enter twice at the end, save, and run `marks_stats.py` again. Read the last line of the error. Then type in the `marks_fixed.py` fix | 7.3 The classic bug |
| 40-48 | ConcepTest 3: vote, pairs, re-vote | 7.3 |
| 48-55 | 7.3 check Q3 (`read(3)` on `Kathmandu`) | 7.3 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): Split, records, missing files (7.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.3 check Q1 | 7.3 |
| 5-12 | `units_avg.py` | 7.3 Numbers on one line |
| 12-25 | Worked example "Finding the topper", then `nested_read.py` | 7.3 |
| 25-35 | Misspell the file name to get FileNotFoundError, then run `topper.py` from the wrong folder (same error, different cause). `safe_open.py`; Figure 7.6 | 7.3 When the file is missing |
| 35-50 | 7.3 "Your turn" (`prices_total.py`); pairs start Practice Q11 (`read_numbers`) | 7.3, Q11 |
| 50-55 | Misconception: `"78" + "92"` at `>>>` | 7.3 misconception 1 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): Appending (7.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Practice Q5 (`readline()` vs `readlines()`) | Q5 |
| 5-15 | Sita's lost Monday. Students type the `log_w`/`log_a` session; Figure 7.7 | 7.4 |
| 15-22 | ConcepTest 2 (`w`, `w`, `a`): vote, pairs, re-vote | 7.4 table |
| 22-27 | The `w`/`a`/`x` table. A file emptied by `w` does **not** go to the Recycle Bin | 7.4 |
| 27-42 | Worked example "Sita's expense log": each student runs `expense_add.py` four times, then `expense_report.py`. Then the Notepad trap: add a line by hand **without** a final Enter, save, add one more expense and run the report | 7.4, misconception 1 |
| 42-50 | `copy_file.py`; show `copy_photo.py` only if a picture is ready | 7.4 Copying a file |
| 50-55 | 7.4 "Your turn" (`mark_present`), run twice | 7.4 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min, lab): seek() and tell() (7.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.4 check Q2 (choose `a`, `w`, `x`) | 7.4 |
| 5-14 | `w+` then `read()` gives `''`; Figure 7.8; `seek(0)`; the `a+` session | 7.5 |
| 14-24 | Students run `positions.py` with `print(pos)` added. They see **6**, not 5. ConcepTest 4 | 7.5 tell() while reading |
| 24-33 | Text-mode rules: `seek(-7, 2)` error; `roll.bin` in binary mode. Then type `f.seek(5)` on `menu.txt` instead of using `pos`: `readline()` gives `'\n'` | 7.5 Text-mode rules |
| 33-42 | `Namaste नमस्ते`: `write()` returns 14, `tell()` returns 26, `seek(9)` gives UnicodeDecodeError | 7.5 Characters versus bytes |
| 42-52 | `counter.py`, then the `r+` misconception (100 becomes 700); show both on the interactive page "The file pointer: read, write, seek, tell" | 7.5 Rewriting with r+ |
| 52-55 | 7.5 check Q3 (`Rs 1500` → `Rs 9000`) | 7.5 |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min, classroom or lab): Two passes, bug hunt, course review
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.5 check Q1 | 7.5 |
| 5-12 | Worked example "Two passes over the marks file": what if we delete `f.seek(0)`? | 7.5 |
| 12-35 | In-class activity: "File bug hunt" (see below) | 7.1-7.5 |
| 35-50 | Exam practice in pairs: Practice Q15 (Maya's tea shop). Check against the marking points in "Answers" | Q15, Answers |
| 50-55 | Course wrap-up: "Connections"; one program that used every unit | Connections |
| 55-60 | Exit ticket, Session 8; set the assignment | |

Keep each lecture segment to 15 minutes or less, and follow it with a vote, a prediction or typing at the machine. If a lab session runs late, set its "Your turn" as homework. Do not cut the typing.

**Demo scripts used above** (checked on Python 3.12; the folder names will differ):
```python
# where.py - which folder is Python standing in?
import os
print("Working folder:", os.getcwd())
print("marks.txt means:", os.path.abspath("marks.txt"))
```
With F5 in IDLE, both lines show the `unit7` folder. From a Command Prompt in the home folder, they show the home folder, so `marks.txt` means a file that does not exist. A script that then opens `marks.txt` stops with `FileNotFoundError: [Errno 2] No such file or directory: 'marks.txt'`, even though the file sits next to the script.

```python
# nepali.py - save a Nepali name, then read it back two ways
with open("name.txt", "w", encoding="utf-8") as f:
    f.write("राम\n")
with open("name.txt", encoding="utf-8") as f:
    print(f.read(), end="")
with open("name.txt", encoding="cp1252") as f:    # the old Windows default
    print(f.read(), end="")
```
Output:
```text
राम
à¤°à¤¾à¤®
```
The same bytes give nonsense when they are read with the wrong rule. Writing `"राम\n"` with no `encoding` on Windows with Python 3.14 or older (the same as `encoding="cp1252"`) stops at once with `UnicodeEncodeError: 'charmap' codec can't encode characters in position 0-2: character maps to <undefined>`.

## ConcepTests

**ConcepTest 1.** What does `marks.txt` contain after this runs?
```python
with open("marks.txt", "w", encoding="utf-8") as f:
    for m in [78, 92, 65]:
        f.write(str(m))
```
A. `78`, `92`, `65` on three lines  B. `789265`  C. `78 92 65`  D. A TypeError stops the program
**Answer: B.** (Checked on Python 3.12: the file holds `'789265'`.) A: thinks `write()` works like `print()` (7.1 misconception 1). C: thinks the loop adds a separator. D: forgets that `str(m)` already turned the number into text, so `write()` accepts it.

**ConcepTest 2.** `log.txt` holds `Day 1`. Then:
```python
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("Day 2\n")
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("Day 3\n")
```
What does the file hold now?
A. `Day 1`, `Day 2`, `Day 3`  B. `Day 2`, `Day 3`  C. `Day 3`  D. `Day 1`, `Day 3`
**Answer: B.** A: thinks `w` adds, like `a` (7.1 misconception 2). C: thinks `a` also empties the file, or that the last open "wins". D: thinks `w` writes only when the file is new, and otherwise does nothing. Follow up: "Which mode would have refused to touch the file?" (`x` gives FileExistsError.)

**ConcepTest 3.** `n.txt` holds `78`, a blank line and `92`, one per line. What does this print?
```python
total = 0
with open("n.txt", encoding="utf-8") as f:
    for line in f:
        if line == "":
            continue
        total = total + int(line)
print(total)
```
A. `170`  B. `ValueError: invalid literal for int() with base 10: '\n'`  C. `78`  D. `0`
**Answer: B.** (Checked on Python 3.12.) A: believes the blank line is `""`, but it is `"\n"`. You must `strip()` **before** you compare. This is the most common wrong answer, so let it win the first vote and then run the code. C: thinks `continue` stops the loop. D: thinks the error is caught silently.

**ConcepTest 4.** On a **lab Windows PC**, `menu.txt` holds `Momo`, `Chowmein`, `Thukpa`, one per line. What does this print?
```python
with open("menu.txt", encoding="utf-8") as f:
    f.readline()
    print(f.tell())
```
A. `4`  B. `5`  C. `6`  D. `1`
**Answer: C** on Windows. On Linux/macOS it prints 5 (both values checked; Windows was simulated with `newline="\r\n"`). A: counts only the letters. B: counts the line ending as one character, which is how Python *shows* it to you, but on Windows it takes 2 bytes. D: thinks `tell()` counts lines. Let each student test it before the re-vote. The lesson is not "remember 6". The lesson is: **save `tell()` in a variable and give it back to `seek()`; never type the number.**

## In-class activity
**"File bug hunt"** (23 min, Session 8, pairs)
Put 6 cards on the projector (or the programs in a shared folder, so pairs can run them). For each card, the pair writes the **cause** in one line and the **fix** in one line. Spend about 3 minutes per card, then call 2-3 pairs to the board.

1. `stats.py` opens `marks.txt`. It works with F5 in IDLE. Sita types `py python\unit7\stats.py` in a Command Prompt at `C:\Users\Sita>` and gets `FileNotFoundError: [Errno 2] No such file or directory: 'marks.txt'`.
2. A program writes marks with `f.write(str(m))` in a loop. Notepad shows `789265`.
3. Ram typed `marks.txt` in Notepad and pressed Enter twice at the end. The total program stops with `ValueError: invalid literal for int() with base 10: '\n'`.
4. Gita added `bus fare,25.00` to `expenses.txt` in Notepad with no Enter at the end, then ran `expense_add.py` for `tea`. Now the report stops with `ValueError: too many values to unpack (expected 2)`.
5. `open("names.txt", "w")` and then `f.write("राम\n")` on a lab PC stops with `UnicodeEncodeError: 'charmap' codec can't encode characters in position 0-2: character maps to <undefined>`.
6. To jump back to line 2 of `menu.txt`, Hari wrote `f.seek(5)`. On his laptop `readline()` gives `'Chowmein\n'`. On the lab PC it gives `'\n'`.

**Expected output:** (1) The working folder is `C:\Users\Sita`, not the script's folder; `cd python\unit7` first, or use F5. (2) `write()` adds no newline; write `str(m) + "\n"`. (3) The blank line is `'\n'`; strip, then skip empty lines with `continue`. (4) The last line had no `\n`, so the new record was glued on (`bus fare,25.00tea,25.00`), and `split(",")` gave 3 parts. Fix the file, end every record with `\n`, and press Enter after the last line in Notepad. (5) No `encoding`, so Windows used cp1252; add `encoding="utf-8"`. (6) The lab PC is Windows, so line 2 starts at 6, and 5 lands between `\r` and `\n`. Save `pos = f.tell()` and use `f.seek(pos)`. (All messages were checked on Python 3.12; cards 5 and 6 were simulated as in the demos above.) Cards 1, 3 and 4 are the mistakes students really meet in the lab, and card 3 prepares Q15(b).

## Exit ticket
**Session 1**
1. You run a script from a Command Prompt in `C:\Users\Ram`. Where does Python look for `marks.txt`? *(in `C:\Users\Ram`)*
2. Write `C:\new\data.txt` safely as a Python string. *(`r"C:\new\data.txt"`)*

**Session 2**
1. Give one difference between `w` and `x` when the file already exists. *(`w` empties it; `x` raises FileExistsError)*
2. Why must you write `encoding="utf-8"` for Nepali text?

**Session 3**
1. Write the line that saves `total` on its own line. *(`f.write(str(total) + "\n")`)*
2. How many bytes is `squares.txt` (1, 4, 9, 16, 25) on the lab PC? *(17; 12 on Linux/macOS)*

**Session 4**
1. What does `int("\n")` do, and why? *(ValueError: nothing is left after the whitespace)*
2. Put these in order: `int()`, `strip()`, `if line == "": continue`.

**Session 5**
1. `"Sita,78".split(",")` gives what? *(`['Sita', '78']`)*
2. Name two different causes of FileNotFoundError. *(wrong name; wrong working folder)*

**Session 6**
1. Which mode for a daily attendance log, and why?
2. Mode `a` and a last line with no `\n`: what happens to the next record? *(it is glued onto that line)*

**Session 7**
1. Why does `read()` after `write()` in `w+` give `''`? *(the pointer is at the end; use `seek(0)`)*
2. On the lab PC, what does `tell()` give after one `readline()` of `city.txt`? Why should a program not type that number? *(11; it is 10 on Linux, so save it from `tell()`)*

**Session 8**
1. Which bug-hunt card would you most likely meet yourself, and how will you avoid it?
2. In `above_average.py`, what happens without `f.seek(0)`? *(pass 2 runs zero times)*

## Common sticking points
- **The working folder (IDLE vs terminal).** F5 in IDLE first moves Python into the script's folder, and the Shell stays there afterwards. A terminal keeps its own folder, the one shown in the prompt. Say: "Python looks for the file *where it is standing*, not where your script is." A fresh IDLE Shell opened from the Start menu stands in IDLE's own start folder, often the Python install folder. So shell demos typed before any F5 save files there; check with `os.getcwd()`. If the lab uses VS Code, its Run button uses the opened folder, not the script's folder. Open the `unit7` folder itself (the notes' "usually" covers this).
- **`w` vs `a` vs `x`.** Use the notes' page picture (7.4): `w` throws the old page away, `a` puts the pen at the bottom, and `x` refuses if a page is already there. Make "Which mode, and what happens if the file exists?" a habit before every `open()`. The data is lost the moment `open(..., "w")` runs, before any `write()`, and it does not go to the Recycle Bin.
- **The missing newline.** Students carry the `print()` habit into `write()`, and Notepad hides the problem until the next read. When a file looks wrong, open it in Notepad with the cursor at the very end: is the last line ended? Prefer `print(value, file=f)` for students who keep forgetting.
- **Blank lines and `int()`.** Show `repr(line)` inside the loop: students *see* `'\n'` and `'  \n'`. Teach the three-step order as one unit: **strip, skip, convert**. A file saved as "UTF-8 with BOM" breaks the first line in the same way (`'\ufeff78'`). Re-save it as plain UTF-8.
- **`seek()`/`tell()` on Windows.** Lab PCs give different numbers from the notes' first values, so expect "the notes are wrong!". The notes give both (Linux/macOS first, then Windows). Turn it into the lesson: `tell()` in text mode is a **ticket**, like a cloakroom token. You hand it back to get your place; you do not do arithmetic with it. Two extra traps: a typed `seek(5)` lands between `\r` and `\n`, and calling `f.tell()` inside `for line in f:` stops with `OSError: telling position disabled by next() call` (checked on 3.12). Use `readline()` in a `while` loop when you need positions.
- **`write()` counts characters, the disk counts bytes.** `f.write("Momo\n")` returns 5, but the file is 6 bytes on Windows. With Nepali text, `write()` returns 14 and `tell()` 26 (7.5). Keep the rule simple: characters for strings, bytes for files.
- **Nepali text.** Boxes in the Command Prompt usually mean a font problem, not a broken file. Open the file in Notepad or the IDLE Shell to check. If the lab has Python 3.15+, the error no longer appears without `encoding=`, but keep teaching `encoding="utf-8"`: students' own laptops may run older versions.

## Assignment idea
**"Pocket-money diary"** (take-home or lab, 1 week)
Write `diary.py`. It shows this menu again and again until the user chooses 0: `1 = add expense, 2 = report, 3 = above-average expenses, 4 = backup, 0 = exit`.
- Option 1 appends one `item,amount` record to `diary.txt` (amount with 2 decimal places).
- Option 2 prints the total and the total per item, and skips blank lines.
- Option 3 reads the file twice with `seek(0)` and prints the expenses above the average.
- Option 4 copies `diary.txt` to `diary_backup.txt`.
- If `diary.txt` does not exist yet, options 2-4 print `No expenses yet.` instead of a traceback.
- At least one item name must be in Nepali (for example `चिया`). Use `encoding="utf-8"` everywhere.
- Submit: the program; a sample run that uses every option; a screenshot of `diary.txt` in Notepad; and 60-100 words that answer: why `a` and not `w` for option 1, and what goes wrong if one record has no `\n`.

**Rubric (10 marks):** records appended, never overwritten (2); report correct, blank lines skipped (2); two-pass above-average with `seek(0)` (2); missing file handled with `try`/`except FileNotFoundError` (1); backup copy correct (1); Nepali item saved and read back correctly (1); explanation correct (1).
