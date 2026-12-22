# Unit 1: Introduction to Python

## Learning objectives
By the end of this unit you will be able to:

1. Define Python and list its main features and uses. *(Remember)*
2. Describe Python's history and explain why Python 2 programs may fail in Python 3. *(Understand)*
3. Install Python on Windows, macOS or Linux and check the installation. *(Apply)*
4. Run Python in interactive mode, script mode, IDLE and a code editor, choosing the right mode for a task. *(Apply)*
5. Use `help()`, `dir()`, docstrings, `pydoc` and docs.python.org to learn how a feature works. *(Apply)*
6. Compare Python with C, C++ and Java, and judge which language suits a given project. *(Analyse, Evaluate)*

## Before you start
This first unit builds on what you know about computers:

- Hardware, software and the operating system (school computer science).
- Files, folders and file extensions such as `.pdf` (everyday computer use).

::: check
1. What is an operating system? Name two operating systems.
2. A file is called `report.pdf`. What does the part `.pdf` tell you, and why does the computer need it?
3. Is a web browser hardware or software? Explain in one sentence.
:::

## The big picture
A cooperative shop in Bhaktapur adds up 200 sales by hand every evening, and often makes mistakes. A five-line program could do it in under a second, every day, without mistakes. To write it, you need a language the computer can follow. In this course, that language is Python.

Unit 1 prepares your tools: what Python is, where it came from, how to install and run it, where to find help, and how it differs from C and Java.

```mermaid
%% caption: Figure 1.1 — Concept map of Unit 1
mindmap
  root((Python))
    What it is
      High-level
      Interpreted
      Features and uses
    History
      Guido van Rossum
      Python 2 to 3
    Installing
      Windows
      macOS and Linux
    Running
      Interactive mode
      Script mode
      IDLE and editors
    Documentation
      help and dir
      docs.python.org
    Comparing
      C, C++, Java
```

## 1.1 What is Python?
A computer understands only patterns of 0s and 1s. You understand English or Nepali. How can you give it instructions that both of you can read? You need a language in the middle.

::: definition
A **program** is a set of instructions that tells a computer how to do a task.

A **programming language** is a formal language with strict rules, used to write programs.

**Python** is a high-level, general-purpose, interpreted programming language. It was designed to be easy to read and easy to write.
:::

In plain words: Python is a language for giving instructions to a computer, and its instructions look close to simple English.

### High-level languages and translators

::: definition
**Machine code** is the set of binary (0 and 1) instructions that a computer's processor (CPU) runs directly.

A **high-level language** is a programming language that is close to human language and hides the details of the hardware. Python, Java and C are high-level languages.

**Source code** is the program text that a programmer writes in a programming language.

A **translator** is a program that changes source code into a form the computer can run. A **compiler** translates the whole program before it runs. An **interpreter** translates and runs the program step by step, while it is running.
:::

```mermaid
%% caption: Figure 1.2 — From human idea to machine code
flowchart LR
  A[Your idea] --> B[Source code]
  B --> C[Translator]
  C --> D[Machine instructions]
  D --> E[CPU runs it]
```

Python's translator is called the **Python interpreter**. Topic 1.4 shows how it works.

### Your first look at Python code
Below, `>>>` is Python waiting for you; the next line is its answer.

```python
>>> print("Namaste, Python!")
Namaste, Python!
>>> 24 * 7
168
```

`print` is a **function**: a named piece of code that does one job (here, showing a value). You *call* it with its name and round brackets. The second command uses Python as a calculator.

### Main features of Python

| Feature | What it means for you |
|---|---|
| Simple, readable syntax | Code looks like short English sentences. (**Syntax** = a language's grammar rules.) |
| Interpreted | You run the source file directly; there is no separate compile step for you to do. |
| Interactive | A `>>>` prompt (topic 1.4) where you type one line and see the result at once. |
| Dynamically typed | You do not declare the type (number, text); Python works it out while running. |
| Free and open source | Free to download and use. **Open source** means anyone may read and change its code. |
| Portable | The same program runs on Windows, macOS and Linux. |
| Large standard library | Many ready-made **modules** (files of ready-made code) for maths, dates, files and the internet. A **library** is a collection of modules. |
| Automatic memory management | Python frees memory you no longer use. |

### Where Python is used
Python is **general-purpose**: it is not tied to one kind of task. It is used for:

- **Web development**, with frameworks such as Django and Flask. (A **framework** is a ready-made structure for building one kind of program, such as a website.) Instagram's servers use Django.
- **Data science and AI**, with libraries such as NumPy, pandas and scikit-learn.
- **Automation**, such as renaming 500 photos or sending reports.
- **Science and engineering**, such as calculations and controlling small devices like the Raspberry Pi.
- **Education**, as a first teaching language.

::: {.example title="Spotting Python's features in a real program"}
A canteen needs the total for 3 plates of momo at Rs 180 each. Here is a complete program, `bill.py`. The names `plates` and `price` are **variables**: names that hold values (Unit 2).

```python
plates = 3
price = 180
print("Total:", plates * price, "rupees")
```

Output:

```text
Total: 540 rupees
```

1. **Readable syntax.** You can almost read the last line aloud.
2. **Dynamic typing.** We never said "plates is a whole number". Python saw `3` and worked it out.
3. **Little extra structure.** No `main` function, no semicolons: three lines are a full program (compare C in topic 1.6). You run it directly with `python bill.py` (`python3 bill.py` on macOS/Linux).
:::

::: misconception
"Python is only a beginner's or toy language, so professionals do not use it." It is tempting because Python is easy to start. In fact, it runs large real systems, such as Instagram's web servers and many machine-learning systems. Easy to learn does not mean weak.
:::

::: keyidea
Python is a free, high-level, interpreted, general-purpose language whose simple syntax lets you solve real problems with few lines of code.
:::

::: check
1. Explain why a computer needs a translator to run a Python program.
2. Which feature of Python lets you type `24 * 7` and see `168` immediately? Explain.
3. Your friend says "Python is a high-level language, so it runs directly on the CPU." What is wrong with this statement?
:::

## 1.2 History of Python
Is Python named after a snake? No. The story starts with a Dutch programmer and a British comedy show.

Python was created by **Guido van Rossum**, a Dutch programmer, at **CWI** (Centrum Wiskunde & Informatica), a research centre in Amsterdam, the Netherlands.

::: definition
The **Python Software Foundation (PSF)** is the non-profit organisation, founded in 2001, that owns the rights to Python and supports its development.
:::

In plain words: one person started Python as a hobby project; today a foundation and a large volunteer community look after it.

### How Python began
At CWI, Guido had worked on a teaching language called **ABC**, which was easy to read but hard to extend. During the Christmas holidays of 1989 he started a new language that kept ABC's readability but was more practical. He named it after the BBC comedy series *Monty Python's Flying Circus*: he wanted a name that was short, unique and slightly mysterious.

### Main milestones

```mermaid
%% caption: Figure 1.3 — Timeline of Python
timeline
  1989 : Guido starts Python at CWI
  1991 : First public release, 0.9.0
  1994 : Python 1.0
  2000 : Python 2.0
  2001 : PSF founded
  2008 : Python 3.0
  2010 : Python 2.7, last 2.x
  2018 : Guido steps down as BDFL
  2019 : Steering Council leads
  2020 : Python 2 end of life
  2025 : Python 3.14
```

Python 2 reached **end of life** (no more fixes of any kind) on **1 January 2020**. **BDFL** ("Benevolent Dictator For Life") was Guido's joking title: he had the final word on every change. He stepped down in 2018. Since 2019, a five-person **Steering Council**, elected by the core developers, leads Python.

Since Python 3.9 (October 2020), a new version comes out every October and gets about five years of fixes. At the time of writing (late 2026), the newest versions are Python 3.14 (October 2025) and Python 3.15 (October 2026). These notes need Python 3.12 or newer.

### Python 2 and Python 3
**Backward compatible** means that programs written for an old version still run on the new one. Python 3 was deliberately *not* backward compatible: its designers fixed old mistakes even though this broke some Python 2 programs.

| Point | Python 2 | Python 3 |
|---|---|---|
| Printing | `print "Hi"` (a statement) | `print("Hi")` (a function, brackets required) |
| `7 / 2` | `3` (drops the fraction) | `3.5` (true division) |
| Text | English letters only, by default | Letters of all languages (Nepali too) and emoji |

Python 2 style code in Python 3 fails:

```text
>>> print "Hello"
  File "<stdin>", line 1
    print "Hello"
    ^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
```

A **SyntaxError** means the code breaks the language's grammar rules, so Python refuses to run it. (Read the **last** line of an error first; the others vary between versions.)

::: {.example title="Reading a version number"}
Your lab computer shows `Python 2.7.18` and your laptop shows `Python 3.12.3`. Which should you use for this course?

1. **Split the number.** Versions have the form *major.minor.micro*: `3.12.3` is major 3, minor 12, bug-fix release 3.
2. **Check the major number.** Lab: 2. Laptop: 3. Different major numbers mean the languages are not fully compatible.
3. **Check support.** Python 2 reached end of life on 1 January 2020: no security fixes, and modern libraries have dropped it.
4. **Decide.** Use the laptop's Python 3.12.3, and ask the lab staff to install a current Python 3.
:::

::: try
A tutorial needs "Python 3.10 or newer". You have `Python 3.9.6`. Step 1: both major numbers are 3, so the language family is the same. Step 2: compare the minor numbers. Is yours new enough? What should you do?
:::

::: misconception
"Python 3.9 is newer than Python 3.12, because 9 is bigger than 1." It is tempting to read a version like a decimal number. It is not one: the parts are separate whole numbers. Compare 9 with 12, so 3.12 is newer than 3.9.
:::

::: keyidea
Guido van Rossum started Python in 1989 at CWI; Python 3 (2008) replaced Python 2, which reached end of life in 2020, so always use Python 3.
:::

::: check
1. Explain why a Python 2 program may fail when you run it with Python 3. Give one example.
2. Put these in order, oldest first: Python 3.0, PSF founded, Python 2 end of life, first public release.
3. Which is newer, Python 3.8.10 or Python 3.13.0? Explain how you decided.
:::

## 1.3 Downloading and Installing Python
You have a new laptop and want to run your first Python program tonight. Where do you get Python, and how do you know the installation worked?

::: definition
**PATH** is a list of folders that the operating system searches when you type a command name (such as `python`) in a terminal.

A **terminal** (called *Command Prompt* or *PowerShell* on Windows, *Terminal* on macOS and Linux) is a window where you type commands as text.
:::

In plain words: download Python from the official website, run the installer, then type a short command to check that the computer can find it.

### Where to download
Download only from the official website, **python.org** → *Downloads*, which offers the latest stable Python 3 for your system. Unknown sites may give old versions or harmful software.

```mermaid
%% caption: Figure 1.4 — Installing Python on each system
flowchart TD
  A[Open python.org] --> B{Your system?}
  B -->|Windows| C[Install, add to PATH]
  B -->|macOS| D[Run .pkg installer]
  B -->|Linux| E[Usually already installed]
  C --> F[Open a terminal]
  D --> F
  E --> F
  F --> G[Check the version]
```

### Windows
As of 2026, python.org offers two routes for Windows and recommends the first.

**Route A: the Python install manager** (listed first on python.org for Python 3.14 and newer)

1. Download the **Python install manager** from python.org and run it.
2. Open Command Prompt and type `py`. The first time, it installs the latest Python for you. It may also ask a few optional setup questions, for example about PATH. Answer `y` (yes) to the PATH question. If you are not sure about any other question, answer `n` (no). (Later, `py install 3.14` adds another version.)

Note: python.org says the traditional installer (Route B) is being phased out. There will be no Route B installer for Python 3.16 or later, so Route A is the future.

**Route B: the traditional installer** (still linked under each release as "Windows installer (64-bit)")

1. Download the 64-bit Windows installer and run it.
2. On the first screen, **tick "Add python.exe to PATH"**, so that `python` works in any terminal.
3. Click **Install Now**.

Both routes give you Python, **IDLE** (a simple editor, topic 1.4) and the **`py` command**. Then check in Command Prompt:

```text
C:\> python --version
Python 3.15.x
C:\> py --version
Python 3.15.x
```

Here `x` is the bug-fix number; you may also see 3.14. The **`py` command** starts the installed Python versions: `py` runs the newest, `py -3.14` runs 3.14. It works even when `python` is not on PATH.

### macOS and Linux
On macOS, download the `.pkg` installer from python.org and double-click it. IDLE appears in *Applications → Python 3.x*. Type `python3`, not `python`:

```text
$ python3 --version
Python 3.12.3
```

Most Linux systems already include Python 3; check with `python3 --version`. If missing, use the package manager, e.g. on Ubuntu `sudo apt install python3` (and `idle3` for IDLE).

The version `3.12.3` above is from the Linux computer used to write these notes; yours will probably be newer. Any Python 3.12 or newer is fine.

::: {.example title="Fixing a failed check on Windows"}
Sita installed Python on Windows 11 with the traditional installer (Route B). She types `python --version` in Command Prompt, but the Microsoft Store opens instead.

1. **Find the cause.** Windows 10 and 11 have a shortcut named `python` that opens the Store; it runs when the real Python is not in PATH. She probably missed the PATH box.
2. **Test the `py` command.** `py --version` shows a version such as `Python 3.15.x`, so Python *is* installed; only PATH is missing.
3. **Fix.** Either use `py` from now on, or run the installer again, choose **Modify**, and tick the option to add Python to the environment variables (PATH).
4. **Check again.** She reopens Command Prompt (a terminal reads PATH only when it starts) and types `python --version`. It now shows the version.
:::

::: try
Arjun uses Ubuntu Linux in the college lab. He types `python --version` and sees `Command 'python' not found`. Step 1: on Linux, Python 3 is usually started with a different command name. What should he type next, and what output tells him Python 3 is installed?
:::

::: misconception
"I installed Python, so typing `python` will always work." Installation can succeed while the terminal still cannot find Python: the folder may not be in PATH, or your system may use the name `python3` or `py`. Always check with `--version`.
:::

::: keyidea
Download Python 3 only from python.org, make sure Python is added to PATH on Windows, and confirm the installation with `python --version`, `python3 --version` or `py --version`.
:::

::: check
1. Explain what PATH is and what goes wrong if Python's folder is not in it.
2. Which command checks Python on (a) Windows (b) macOS (c) Linux?
3. Why download Python only from python.org?
:::

## 1.4 Running Python
Where do you actually type code, and what happens to it after you press Enter?

::: definition
An **expression** is a piece of code that produces a value, such as `24 * 7` or `"ram".upper()`.

A **statement** is one complete instruction to Python, such as `print("Hi")`.

**Interactive mode** means typing one statement at a time at the `>>>` prompt and seeing each result immediately. It is also called the Python **shell** or **REPL** (Read–Evaluate–Print Loop).

**Script mode** means saving a whole program in a file with the extension `.py` (a **script**) and running the whole file at once.
:::

In plain words: interactive mode is a conversation; script mode is writing a letter and posting it all at once.

### Interactive mode
Type `python` (Windows) or `python3` (macOS, Linux) in a terminal. Python shows its version, then the **prompt** `>>>`. REPL names the cycle: **Read** what you type, **Evaluate** it, **Print** the result, **Loop** back for the next line.

```python
>>> 150 + 250
400
>>> "Kathmandu".upper()
'KATHMANDU'
```

`.upper()` gives the text in capital letters. For a statement needing more lines, Python shows the continuation prompt `...`; an empty line ends it. To leave, type `exit()`. Interactive mode suits quick tests, but your code is lost when you close it.

::: {.keyidea title="Error messages on newer Python"}
The outputs in these notes come from Python 3.12. On Python 3.13 and newer, interactive mode shows `File "<python-input-0>"` instead of `File "<stdin>"` (the number counts your inputs). Newer versions may also show your line of code again, use colours, and give extra detail in some error messages. The last line is what matters: the error name and the main message.
:::

### Script mode
Type the program into a file, save it with a `.py` extension, and run it from the terminal:

```python
# hello.py - my first script
print("Hello from a script!")
print("2 + 3 =", 2 + 3)
```

```text
$ python3 hello.py
Hello from a script!
2 + 3 = 5
```

A line starting with `#` is a **comment**: a note for humans that Python ignores. On Windows, type `python hello.py` or `py hello.py`, in the folder where you saved the file.

One key difference: interactive mode *automatically* shows the value of an expression; script mode does not. A script containing only `3 * 180` runs without error but shows **nothing**. In a script, use `print()`.

### IDLE and code editors
**IDLE** (Integrated Development and Learning Environment) comes with Python and needs no setup. Its **Shell** window is interactive mode with coloured code. For a script, choose *File → New File*, type the program, save it as a `.py` file, and choose *Run → Run Module* (**F5**); the output appears in the Shell.

For bigger programs, programmers use an **IDE** (Integrated Development Environment: editor, run button and mistake-finding tools in one). In the free editor **Visual Studio Code** (VS Code), install the *Python* extension, open a `.py` file and click the *Run* (triangle) button; output appears in a terminal panel.

### What happens when you run a program
Python is called "interpreted", but there is one hidden step.

::: definition
**Bytecode** is a set of simple, low-level instructions made from Python source code. It is not machine code; it is designed for the Python Virtual Machine.

The **Python Virtual Machine (PVM)** is the part of the Python interpreter that runs bytecode one instruction at a time.
:::

```mermaid
%% caption: Figure 1.5 — How Python runs a program
flowchart LR
  A["hello.py (source)"] --> B[Compiler]
  B --> C[Bytecode]
  C --> D["PVM (interpreter)"]
  D --> E[Output]
```

As Figure 1.5 shows, when you run `hello.py`:

1. Python's **compiler** checks the grammar and turns the source code into bytecode. A SyntaxError stops everything here; no line runs.
2. The **PVM** carries out the bytecode instructions one by one. Errors such as dividing by zero appear here, while the program runs.

Both steps happen automatically. For files *imported* by other programs, Python also saves the bytecode as `.pyc` files in a `__pycache__` folder, so later runs can skip compiling. The Python from python.org is called **CPython**, because it is written in C.

::: {.example title="Choosing a mode and running a script in IDLE"}
Your hostel charges Rs 4,500 per month for food. You want a program, kept for later, that prints the cost for 1, 6 and 12 months.

1. **Choose the mode.** You want to keep the code, so use script mode.
2. **Open IDLE**, choose *File → New File*, and type the program with `print()`, because a script does not show values automatically:

```python
# mess_fee.py - food cost for different periods
print("1 month:", 4500 * 1)
print("6 months:", 4500 * 6)
print("12 months:", 4500 * 12)
```

3. **Save** it as `mess_fee.py`; the `.py` extension marks a Python program.
4. **Run** it with *Run → Run Module* (F5). The Shell window shows:

```text
1 month: 4500
6 months: 27000
12 months: 54000
```
:::

::: try
Write a script `minutes.py` that prints the number of minutes in a day and in a week. Step 1: a day has 24 hours of 60 minutes, so the first line is `print("Minutes in a day:", 24 * 60)`. Now write the second line, and state exactly what the script prints.
:::

::: misconception
"My script has no errors but shows nothing, so Python is broken." It is tempting because there is no error message. The script probably contains only expressions such as `3 * 180`, and script mode does not echo values. Wrap them in `print()`.
:::

| Criterion | Interactive mode | Script mode |
|---|---|---|
| How code is entered | one statement at a time at `>>>` | whole program in a `.py` file |
| When it runs | immediately after Enter | when you run the file |
| Shows expression values | automatically | only with `print()` |
| Code saved? | no, lost when you exit | yes, in the file |
| Best for | testing, quick calculations | real programs, assignments |

::: keyidea
Use interactive mode to try small ideas and script mode to keep programs; either way, Python compiles your code to bytecode and the PVM runs it.
:::

::: check
1. `10 * 12` at the `>>>` prompt shows `120`, but the same line in a script shows nothing. Explain why.
2. Which mode suits (a) checking what `"ram".upper()` returns (b) a lab assignment to submit? Why?
3. Explain what the PVM does, and at which step a SyntaxError is found.
:::

## 1.5 Python Documentation
You see someone use `round(7.5)` and it gives `8`. You try `round(6.5)` and expect `7`, but Python gives `6`. Is Python wrong? Before you ask anyone, Python can explain itself, if you know where to look.

::: definition
A **docstring** (documentation string) is a text in triple quotes, written as the first line inside a function, module or class, that explains what it does. Python stores it and shows it through `help()`.
:::

In plain words: Python's documentation is its instruction manual, and docstrings are the small pages of it built into Python itself.

### The online documentation: docs.python.org
The official documentation, **docs.python.org**, is free and has a version menu. Its main parts are:

- **Tutorial**: an introduction for beginners.
- **Library Reference**: every built-in function and standard module, such as `print()`, `round()` and `math`.
- **Language Reference**: the exact grammar rules.
- **Python Setup and Usage**: installing and running Python.

### help(): the built-in manual
In interactive mode, `help(name)` shows the docstring of a function or module:

```text
>>> help(len)
Help on built-in function len in module builtins:

len(obj, /)
    Return the number of items in a container.
```

This text is the docstring of `len`. The line after the title shows how to call the function. `help()` with empty brackets starts an interactive help system (type `quit` to leave). For long text, press `q` to close it.

### dir(): what is inside?
`dir(x)` returns a list of the names available inside `x`. To use the `math` module (a library of maths functions), you first `import` (load) it:

```python
>>> import math
>>> "sqrt" in dir(math)
True
>>> math.sqrt(144)
12.0
```

The full list is long, so we only asked whether `sqrt` is in it.

In Unit 5 you will write docstrings for your own functions, so that `help()` can explain them too.

### pydoc
**pydoc** comes with Python and shows the same documentation from the terminal:

```text
$ python3 -m pydoc math.sqrt
Help on built-in function sqrt in math:

math.sqrt = sqrt(x, /)
    Return the square root of x.
```

`python3 -m pydoc -b` shows all installed documentation as a web page in your browser. (On Windows: `py -m pydoc`.)

```mermaid
%% caption: Figure 1.6 — Where to look for help
flowchart TD
  A[Question about Python] --> B{What do you need?}
  B -->|How to call it| C["help() or pydoc"]
  B -->|Names available| D["dir()"]
  B -->|Full detail| E[docs.python.org]
```

::: {.example title="Solving the round() mystery"}
Why does `round(6.5)` give `6` but `round(7.5)` give `8`?

1. **Reproduce it** in interactive mode:

```python
>>> round(7.5)
8
>>> round(6.5)
6
```

2. **Ask help().** `help(round)` says: "Round a number to a given precision in decimal digits. The return value is an integer if ndigits is omitted or None." Useful, but nothing about exact halves.
3. **Go to docs.python.org.** In the Library Reference, *Built-in Functions → round()* explains that a value exactly halfway between two choices is rounded toward the **even** one. So `6.5` becomes `6` and `7.5` becomes `8`.
4. **Conclude.** Python follows a documented rule ("round half to even"). `help()` gave the summary; the full documentation gave the detail.
:::

::: misconception
"If I don't know something, the fastest way is to search online forums." It is tempting because forums are quick, but their answers are often old (even Python 2) or wrong. Check `help()` and docs.python.org first: they match your version.
:::

::: keyidea
`help()` and `pydoc` give a quick summary, `dir()` lists what is available, and docs.python.org gives the complete, official detail.
:::

::: check
1. You want to know which names are available in the `math` module. Which function do you use, and what does it return?
2. Explain the difference between a comment and a docstring.
3. `help(round)` did not explain why `round(6.5)` gives `6`. Where did we find the answer, and what was the rule?
:::

## 1.6 Comparing Python
You will probably study C or Java later. Why start with Python, and when would a professional choose C or Java instead?

::: definition
In a **statically typed** language (C, C++, Java), you declare the type of each variable in the source code, and the compiler checks types *before* the program runs.

In a **dynamically typed** language (Python), a variable has no fixed declared type; the type belongs to the value, and it is checked *while* the program runs.
:::

In plain words: in C or Java you must label a box "whole numbers only" before using it; in Python you just put a value in the box.

### Hello, World! in C, Java and Python
"Hello, World!", a program that prints one line, is the traditional first program in every language.

**C**

```c
#include <stdio.h>

int main(void) {
    printf("Hello, World!\n");
    return 0;
}
```

**Java** (must be saved as `Hello.java`)

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**Python**

```python
print("Hello, World!")
```

C++ looks almost the same as C, but prints with `std::cout << "Hello, World!";`. All three programs above print exactly the same output:

```text
Hello, World!
```

C and Java need a `main` function (in Java, inside a class), braces and semicolons. Python needs one line.

### How each language is translated

```mermaid
%% caption: Figure 1.7 — Compiled vs interpreted
flowchart LR
  subgraph CC["C / C++"]
    A1[Source] --> A2[Compiler] --> A3[Machine code]
  end
  subgraph J[Java]
    B1[Source] --> B2[javac] --> B3[Bytecode] --> B4[JVM]
  end
  subgraph P[Python]
    C1[Source] --> C2[Bytecode] --> C3[PVM]
  end
```

- **C and C++**: a compiler turns the whole program into machine code (an `.exe` file on Windows) before it runs. This is fast, but you must recompile for each type of computer.
- **Java**: `javac` compiles to bytecode, which the **JVM** (Java Virtual Machine) runs. The JVM also turns often-used bytecode into machine code while running, so Java is fast.
- **Python**: compiles to bytecode invisibly, and the PVM interprets it.

### Indentation instead of braces
**Indentation** means the spaces at the start of a line. In C and Java, braces `{ }` group lines and indentation is only for looks. In Python, indentation *is* the grammar. Here the `print` line should belong to the `if` (a decision, Unit 4), but it is not indented:

```text
>>> if 5 > 3:
... print("yes")
  File "<stdin>", line 2
    print("yes")
    ^
IndentationError: expected an indented block after 'if' statement on line 1
```

So Python forces neat code.

### Typing: when are mistakes caught?
Java's compiler refuses `int x = 10; x = "ten";` before the program runs. Python allows it, because the type belongs to the value:

```python
>>> x = 10
>>> type(x)
<class 'int'>
>>> x = "ten"
>>> type(x)
<class 'str'>
```

`type()` gives a value's type: `int` is a whole number, `str` is text. Python still refuses meaningless mixes, such as adding text to a number, but only when that line runs.

### Comparison table

| Criterion | C | C++ | Java | Python |
|---|---|---|---|---|
| Translation | compiled to machine code | compiled to machine code | compiled to bytecode, run by the JVM | compiled to bytecode automatically, run by the PVM |
| Typing | static | static | static | dynamic |
| Code blocks | braces `{ }` | braces `{ }` | braces `{ }` | indentation |
| Memory management | manual (`malloc`/`free`) | manual or semi-automatic (smart pointers) | automatic (garbage collector) | automatic |

### Advantages and disadvantages of Python

| Advantages | Disadvantages |
|---|---|
| Easy to read, write and learn | Slower than C, C++ and Java for heavy calculations |
| Fewer lines, so faster development | Type mistakes found only when the line runs |
| Huge standard and extra libraries | Uses more memory than C |
| Runs on all major systems | Rarely used for mobile apps or low-level device code |
| Free, open source, large community | The running computer needs Python installed |

::: {.example title="Choosing a language for three projects"}
A Lalitpur software company has three projects. Which language suits each?

1. **A script that reads 300 survey forms and prints the average score.** Writing time matters more than running time; 300 forms take under a second in any language, and ready-made libraries help. **Choose Python.**
2. **A 3D racing game that must draw 60 frames per second.** Every millisecond counts and memory must be controlled closely. **Choose C++**, which compiles to fast machine code.
3. **A large banking system built by 40 developers.** Static typing catches many mistakes before the program runs, which matters for big teams and money. **Java** is a common choice.

No language is "best": match the project's needs (speed, safety, development time) to each language's strengths.
:::

::: misconception
"Python is interpreted, so it has no compiler at all." It is tempting because we call Python "interpreted". But Python does compile your source code into bytecode before the PVM runs it; it is called interpreted because that bytecode is interpreted, not turned into a machine-code file.
:::

::: keyidea
C and C++ trade ease for speed, Java trades some ease for safety in large systems, and Python trades some speed for simplicity and fast development.
:::

::: check
1. Explain why `x = 10` followed by `x = "ten"` works in Python but not in Java.
2. A program must run as fast as possible on a small device with little memory. Python or C? Justify.
3. What goes wrong if you forget to indent the line under an `if` in Python, and why not in C?
:::

## Connections
This unit built on your computer knowledge: the operating system finds programs through PATH, and extensions such as `.py` say what a file contains.

Unit 2 starts real programming: `print()`, variables, the `int` and `str` types you met with `type()`, and `input()`. Indentation becomes central in Unit 4 (control statements), and docstrings return in Unit 5 (functions). In industry, installing the right version, running scripts and reading documentation are daily work.

## Summary
- Python is a free, high-level, general-purpose, interpreted language with simple, readable syntax.
- Guido van Rossum started Python at CWI in 1989; the name comes from *Monty Python's Flying Circus*.
- Python 3.0 (2008) was not backward compatible; Python 2 reached end of life on 1 January 2020, so always use Python 3.
- Install from python.org, make sure Python is on PATH, and check with `python --version`, `python3 --version` or `py --version`.
- Interactive mode (`>>>`) runs one statement at a time and shows values automatically; script mode runs a saved `.py` file and needs `print()`.
- Python compiles source code to bytecode, which the Python Virtual Machine (PVM) runs.
- `help()` and `pydoc` show docstrings, `dir()` lists available names, and docs.python.org is the complete official reference.
- Unlike C, C++ and Java, Python is dynamically typed, uses indentation for blocks and needs fewer lines, but is slower for heavy calculations.

## Key terms
| Term | Meaning |
|---|---|
| Program | a set of instructions that tells a computer how to do a task |
| Programming language | a formal language with strict rules used to write programs |
| Python | a high-level, general-purpose, interpreted language designed to be easy to read |
| Machine code | binary instructions that the CPU runs directly |
| High-level language | a language close to human language that hides hardware details |
| Source code | the program text a programmer writes |
| Translator | a program that turns source code into a form the computer can run |
| Compiler | a translator that translates the whole program before it runs |
| Interpreter | a translator that translates and runs a program step by step |
| Python Software Foundation (PSF) | the non-profit, founded 2001, that owns Python's rights and supports it |
| PATH | the list of folders the operating system searches for commands |
| Terminal | a window where you type text commands |
| Expression | a piece of code that produces a value, such as `24 * 7` |
| Statement | one complete instruction to Python, such as `print("Hi")` |
| Interactive mode (REPL) | typing one statement at a time at `>>>` and seeing results at once |
| Script mode | saving a program in a `.py` file and running the whole file |
| Bytecode | low-level instructions made from source code, run by the PVM |
| Python Virtual Machine (PVM) | the part of the interpreter that runs bytecode |
| Docstring | a triple-quoted text at the start of a function, module or class that explains it |
| Static typing | types declared in code and checked before the program runs |
| Dynamic typing | types belong to values and are checked while the program runs |

## Practice questions

### Short answer
**Q1.** What is Python? Write any two features of Python. *[2 marks · Remember]*

**Q2.** Who developed Python, and where does the name "Python" come from? *[2 marks · Remember]*

**Q3.** Differentiate between interactive mode and script mode. *[2 marks · Understand]*

**Q4.** What is the use of the `help()` and `dir()` functions? *[2 marks · Remember]*

**Q5.** Why should you tick "Add python.exe to PATH" when installing Python on Windows? *[2 marks · Understand]*

**Q6.** A student runs `print "Good morning"` and gets a SyntaxError. Explain the cause and correct the line. *[2 marks · Apply]*

**Q7.** A script `fee.py` contains only the line `12 * 4500`. When run, it shows nothing. Why? Rewrite it so that it shows the result, and state the output. *[2 marks · Apply]*

### Medium answer
**Q8.** Describe the history of Python from its beginning to the present day. *[5 marks · Remember]*

**Q9.** Explain, with a diagram, how a Python program is executed. *[5 marks · Understand]*

**Q10.** Compare Python with C under five headings. *[5 marks · Analyse]*

**Q11.** Write the steps to download and install Python on Windows and to check that the installation was successful. *[5 marks · Apply]*

### Long answer
**Q12.** Explain the features and applications of Python. Discuss its limitations, and evaluate whether it is a good first programming language for engineering students. *[10 marks · Evaluate]*

**Q13.** Describe the different ways of running Python code (interactive mode, script mode, IDLE and a code editor). Write a script that prints the number of seconds in an hour and in a day, explain how to run it, and show its output. *[10 marks · Apply]*

### Application
**Q14.** Your college's new lab has 40 Windows computers. On day one: (a) typing `python` opens the Microsoft Store; (b) a script runs without error but shows no output; (c) a senior advises installing Python 2.7 "because my old notes use it"; (d) a student asks how to learn what `round()` does without the internet. As lab assistant, diagnose each problem and advise, with reasons. *[10 marks · Evaluate]*

## Answers

### Before you start
1. An operating system is the main software that manages the computer's hardware and runs other programs. Examples: Windows, macOS, Linux (also Android).
2. `.pdf` is the file extension. It tells the computer the type of file (a PDF document), so the computer knows which program should open it.
3. Software. A web browser is a program (instructions), not a physical part of the computer you can touch.

### 1.1 What is Python?
1. The CPU understands only machine code (0s and 1s). Python source code is written in a high-level language, so a translator (the Python interpreter) must change it into instructions the computer can run.
2. Python's interactive mode: the `>>>` prompt evaluates each line as soon as you press Enter and shows the result at once. (Being interpreted also helps, because you never run a separate compile step yourself.)
3. A high-level language cannot run directly on the CPU. It must first be translated (by a compiler or interpreter) into a form the machine can run. "High-level" means close to human language, which is exactly why translation is needed.

### 1.2 History of Python
1. Python 3 was not designed to be backward compatible: it changed some rules to fix old design problems. Example: in Python 2 `print "Hi"` was a statement; in Python 3 `print` is a function and needs brackets, so `print "Hi"` gives a SyntaxError. Also `7 / 2` gave `3` in Python 2 but gives `3.5` in Python 3.
2. First public release (1991), PSF founded (2001), Python 3.0 (2008), Python 2 end of life (2020).
3. Python 3.13.0. The major numbers are both 3, so compare the minor numbers as whole numbers: 13 is greater than 8. (Do not read "3.8" as a decimal.)

**Your turn:** Compare the minor numbers: 9 is less than 10, so Python 3.9.6 is older than 3.10 and is **not** new enough. Install a newer Python 3 (for example 3.14 or 3.15) from python.org, then check with `python --version` that the new version is the one being used.

### 1.3 Downloading and Installing Python
1. PATH is the list of folders that the operating system searches when you type a command. If Python's folder is not in PATH, typing `python` gives "not recognized" or "not found" (on Windows it may open the Microsoft Store), even though Python is installed.
2. (a) Windows: `python --version` or `py --version`. (b) macOS: `python3 --version`. (c) Linux: `python3 --version`.
3. python.org is the official source, so the file is genuine, current and free of harmful software. Other sites may offer old versions, changed installers or malware.

**Your turn:** He should type `python3 --version`. An output such as `Python 3.12.3` (any version starting with `Python 3.`) shows that Python 3 is installed. On Linux the command name `python` may not exist at all; `python3` is the standard name. If `python3` is also not found, he asks the lab staff to run `sudo apt install python3`.

### 1.4 Running Python
1. In interactive mode, Python automatically shows the value of any expression you type (the "Print" step of REPL). In script mode, Python does not show values automatically; it only shows what you pass to `print()`. Write `print(10 * 12)` in the script.
2. (a) Interactive mode: it is a quick, one-line test and you see the answer at once (`'RAM'`). (b) Script mode: the code must be saved, rerun and submitted as a `.py` file.
3. The PVM (Python Virtual Machine) reads the bytecode instructions one by one and carries them out. A SyntaxError is found earlier, in the compile step that turns source code into bytecode, so no line of the program runs.

**Your turn:** The second line is `print("Minutes in a week:", 24 * 60 * 7)`. The script prints:

```text
Minutes in a day: 1440
Minutes in a week: 10080
```

### 1.5 Python Documentation
1. Use `dir(math)` (after `import math`). It returns a list of the names (functions and values) defined in the `math` module, such as `sqrt`.
2. A comment starts with `#` and is completely ignored by Python; it is only for people reading the source code. A docstring is a triple-quoted text at the start of a function, module or class; Python keeps it (in `__doc__`) and shows it through `help()` and `pydoc`.
3. In the official documentation at docs.python.org (Library Reference, Built-in Functions, `round()`). The rule: a value exactly halfway between two choices is rounded to the even choice ("round half to even"), so `6.5` → `6` and `7.5` → `8`.

### 1.6 Comparing Python
1. Python is dynamically typed: a variable is just a name, and the type belongs to the value, so `x` can refer to an `int` and later to a `str`. Java is statically typed: `int x` declares that `x` can only hold integers, and the compiler refuses to store a `String` in it.
2. C. It compiles to fast machine code and gives the programmer close control of memory, so it suits a small device with little memory. Python needs an interpreter, uses more memory and runs heavy work more slowly.
3. Python gives an IndentationError, because in Python indentation shows which lines belong to the `if`. C uses braces `{ }` to mark blocks, so indentation in C is only for readability and does not change the meaning.

### Practice questions
**Q1.** Python is a free, high-level, general-purpose, interpreted programming language designed to be easy to read and write. Features (any two): simple readable syntax; interpreted (runs line by line, no separate compile step); interactive mode (instant results); dynamically typed; free and open source; portable across Windows, macOS and Linux; large standard library.

**Q2.** Python was developed by Guido van Rossum, who started it in December 1989 at CWI in Amsterdam, the Netherlands. The name comes from the BBC comedy series *Monty Python's Flying Circus*, not from the snake.

**Q3.** In interactive mode you type one statement at a time at the `>>>` prompt and see each result immediately; the code is not saved. In script mode you save the whole program in a `.py` file and run the file; the code is kept, and results are shown only with `print()`.

**Q4.** `help(x)` shows the documentation (docstring) of a function or module, for example `help(len)` shows how to call `len` and what it returns. `dir(x)` returns a list of the names available inside an object or module, for example `dir(math)` lists `sqrt` and many other names.

**Q5.** PATH is the list of folders the operating system searches for commands. Ticking the box adds Python's folder to PATH, so you can type `python` in any terminal. Without it, Windows cannot find Python and may open the Microsoft Store instead.

**Q6.** This is Python 2 syntax. In Python 3, `print` is a function, so its value must be inside brackets; without them the code breaks the grammar rules, giving a SyntaxError. Correct line: `print("Good morning")`.

**Q7.** In script mode, Python does not automatically display the value of an expression (only interactive mode does), so the result 54000 is calculated but never shown. Corrected script: `print(12 * 4500)`. Output: `54000`.

**Q8.** Marking points:

- Guido van Rossum started Python in 1989 (Christmas holidays) at CWI, Amsterdam, building on the ABC language; named after *Monty Python's Flying Circus* (1)
- First public release 0.9.0 in 1991; Python 1.0 in 1994 (1)
- Python 2.0 in 2000; PSF founded in 2001 (1)
- Python 3.0 in 2008, not backward compatible; Python 2.7 the last 2.x (2010); Python 2 end of life on 1 January 2020 (1)
- Guido stepped down as BDFL in 2018; Steering Council since 2019; a new version every October, Python 3.14 in October 2025 (1)

Model answer: Python was created by Guido van Rossum, a Dutch programmer. He started it during the Christmas holidays of 1989, while working at CWI (Centrum Wiskunde & Informatica), a research centre in Amsterdam. He had worked on a teaching language called ABC, which was easy to read but hard to extend, and he wanted a language as readable as ABC but more practical. He named it after the BBC comedy series *Monty Python's Flying Circus*.

The first public release, version 0.9.0, appeared in 1991, and Python 1.0 followed in 1994. Python 2.0 was released in 2000. In 2001 the Python Software Foundation (PSF), a non-profit organisation, was founded to own Python's rights and support its development.

In 2008 Python 3.0 was released. It fixed old design problems, such as making `print` a function and making `7 / 2` give `3.5`, but it was not backward compatible, so many Python 2 programs needed changes. Python 2.7 (2010) was the last Python 2 version, and Python 2 reached its end of life on 1 January 2020.

Guido led the project as "Benevolent Dictator For Life" (BDFL), the person with the final word on every change, until he stepped down in 2018. Since 2019 an elected five-person Steering Council leads Python. Today a new Python 3 version is released every October; Python 3.14 was released in October 2025.

**Q9.** Marking points:

- Source code written in a `.py` file and run with `python file.py` (1)
- Compiler checks syntax and converts source code to bytecode; SyntaxErrors are found here (1)
- Bytecode: simple low-level instructions for the PVM, not machine code; saved as `.pyc` in `__pycache__` for imported files (1)
- PVM reads and executes bytecode one instruction at a time; run-time errors appear here (1)
- Correct diagram: source → compiler → bytecode → PVM → output (1)

Model answer: When you type `python hello.py`, the Python interpreter (CPython, the standard implementation from python.org) runs the program in two stages, both automatically.

```mermaid
%% caption: Figure 1.8 — Execution of a Python program
flowchart LR
  A["hello.py"] --> B[Compiler]
  B --> C[Bytecode]
  C --> D[PVM]
  D --> E[Output]
```

First, the compiler reads the source code. It checks that the code follows Python's grammar rules. If it finds a mistake such as a missing bracket, it reports a SyntaxError and nothing in the program runs. If the code is correct, the compiler translates it into bytecode. Bytecode is a set of simple, low-level instructions. It is not machine code; it is designed for the Python Virtual Machine. For files that are imported by other programs, Python saves the bytecode as `.pyc` files in a `__pycache__` folder, so later runs can skip compiling.

Second, the Python Virtual Machine (PVM) runs the bytecode. It takes one instruction at a time and carries it out, for example adding two numbers or printing text. Errors that can only be seen while the program runs, such as dividing by zero or adding text to a number, are reported at this stage.

Because the programmer never sees a separate compile step and the bytecode is interpreted by the PVM, Python is called an interpreted language, even though a compile step happens inside it.

**Q10.** Marking points (1 mark per correctly compared heading, any five):

- Translation: C compiled to machine code; Python compiled to bytecode and interpreted by the PVM
- Typing: C static (declare types, checked before running); Python dynamic (checked while running)
- Syntax / blocks: C uses braces and semicolons; Python uses indentation and line ends
- Program length: Hello World needs several lines in C, 1 in Python
- Speed: C very fast; Python slower for heavy calculation
- Memory: C manual (`malloc`/`free`); Python automatic
- Uses: C for operating systems and devices; Python for web, data science, scripting

Model answer:

| Heading | C | Python |
|---|---|---|
| Translation | A compiler turns the whole program into machine code before it runs. | Source is compiled automatically to bytecode, which the PVM interprets. |
| Typing | Static: every variable's type is declared, e.g. `int x;`, and checked before running. | Dynamic: no declarations; the type belongs to the value and is checked while running. |
| Blocks and syntax | Braces `{ }` mark blocks; every statement ends with `;`. | Indentation marks blocks; a statement ends at the end of the line. |
| Program length | Hello World needs `#include`, a `main` function and several lines. | Hello World is one line: `print("Hello, World!")`. |
| Speed and memory | Very fast; the programmer manages memory with `malloc` and `free`. | Slower for heavy calculation; memory is managed automatically. |

In short, C gives speed and close control of the hardware, which suits operating systems and small devices. Python gives simplicity and fast development, which suits beginners, scripting, web development and data science.

**Q11.** Marking points (either route earns full marks):

- Open python.org → Downloads, the official and safe source, and download for Windows (1)
- Install by either route: (A) the Python install manager, run `py`, which installs the latest Python and may offer to add commands to PATH (answer `y`); or (B) the traditional 64-bit installer, tick "Add python.exe to PATH" and click Install Now (1)
- Reason for the PATH step: PATH is the list of folders Windows searches for commands, so `python` then works in any terminal (1)
- Open Command Prompt and type `python --version` (or `py --version`); a line such as `Python 3.15.x` confirms success (1)
- Further check / troubleshooting: type `python` to get the `>>>` prompt or open IDLE; if the Microsoft Store opens, PATH is missing, so use `py` or fix PATH (1)

Model answer: First, open a web browser and go to the official website, python.org, and choose *Downloads* for Windows. The official site guarantees a genuine, current and safe file. As of 2026, python.org offers two routes, and either is acceptable.

Route A, which python.org recommends for Python 3.14 and newer, is the Python install manager. Download it and run it. Then open Command Prompt and type `py`. The first time, it installs the latest Python and may ask a few optional setup questions; answer `y` to the PATH question.

Route B is the traditional 64-bit Windows installer. Run it, and on the first screen tick "Add python.exe to PATH". Then click *Install Now*. This installs Python, IDLE and the `py` command.

In both routes, the PATH step matters. PATH is the list of folders Windows searches when you type a command, so this step lets you type `python` in any terminal.

Next, check the installation. Open a new Command Prompt and type `python --version`. A reply such as `Python 3.15.x` shows that Python is installed and can be found. `py --version` should give the same version.

Finally, type `python` to start interactive mode. The `>>>` prompt appears; type `print("Hello")` to test it and `exit()` to leave. If typing `python` opens the Microsoft Store instead, Python's folder is not in PATH. Use the `py` command, or (Route B) run the installer again, choose *Modify*, and add Python to the environment variables.

**Q12.** Marking points:

- Definition of Python (high-level, general-purpose, interpreted, free) (1)
- Features, at least five, each explained: readable syntax, interpreted, interactive prompt, dynamic typing, free and open source, portable, large standard library, automatic memory management (3)
- Applications, at least four with examples: web (Django, Instagram), data science and AI, automation, science/devices, education (2)
- Limitations: slower for heavy calculations, type mistakes found only when the line runs, more memory, rarely used for mobile/low-level work (2)
- Evaluation as a first language with a justified conclusion (2)

Model answer: Python is a free, high-level, general-purpose, interpreted programming language created by Guido van Rossum. It was designed to be easy to read and write.

*Features.* Its syntax is simple and readable: `print("Total:", plates * price)` reads almost like English. It is interpreted, so you run the source file directly, and it has an interactive `>>>` prompt where you see each result at once. It is dynamically typed: you do not declare types; Python works them out while the program runs. It is free and open source, so anyone may use it and read its code. It is portable across Windows, macOS and Linux. Its large standard library offers ready-made modules for maths, dates, files and the internet, and it frees unused memory automatically.

*Applications.* Python is used for web development with frameworks such as Django (Instagram's servers use Django); for data science and AI with libraries such as NumPy and pandas; for automation, such as renaming hundreds of photos; for science and for controlling devices such as the Raspberry Pi; and in education.

*Limitations.* Python is slower than C, C++ and Java for heavy calculations, because the PVM interprets its bytecode. Type mistakes, such as adding text to a number, are found only when that line runs. It uses more memory than C, it is rarely used for mobile apps or low-level device code, and the computer that runs a program needs Python installed.

*Evaluation as a first language.* For engineering students who have never programmed, Python is a strong first choice. Its short syntax lets them focus on solving problems instead of braces, semicolons and declarations: Hello World is one line. The interactive prompt gives instant feedback, and forced indentation teaches neat code from day one. Python stays useful later in data analysis, automation and AI. The weakness is that students see less of how types and memory work inside the machine. They can learn this later, in a C or data structures course, once they already think like programmers. Overall, the benefits clearly outweigh the limitations, so Python is a good first language.

**Q13.** Marking points:

- Interactive mode: `>>>` prompt, REPL, results shown immediately, code not saved, used for testing (2)
- Script mode: `.py` file run with `python file.py`, code saved, needs `print()` to show values (2)
- IDLE: Shell and Editor windows, File → New File, save, Run → Run Module (F5) (2)
- Code editor such as VS Code with the Python extension, Run button and terminal panel (1)
- Correct script with comments (1.5)
- Correct output and explanation of how to run it (1.5)

Model answer: Python code can be run in four main ways.

*Interactive mode.* Type `python` (Windows) or `python3` (macOS, Linux) in a terminal to get the `>>>` prompt. This is the REPL (Read–Evaluate–Print Loop): Python reads a line, evaluates it, prints the result and waits again. Typing `150 + 250` shows `400` at once. It is ideal for quick tests, but the code is lost when you type `exit()`.

*Script mode.* Save the whole program in a file with the extension `.py` and run it with `python file.py` (`python3` on macOS/Linux, or `py` on Windows). The code is kept, so it can be rerun and shared. A script does not display the value of an expression automatically, so you must use `print()`.

*IDLE.* IDLE comes with Python. Its Shell window works like interactive mode. For a script, choose *File → New File*, type the program, save it as a `.py` file and choose *Run → Run Module* (F5); the output appears in the Shell.

*A code editor.* For bigger programs, an editor such as Visual Studio Code is used. With its Python extension installed, you open a `.py` file and click the Run button; the output appears in a terminal panel.

*The script.* An hour has 60 minutes of 60 seconds; a day has 24 hours.

```python
# seconds.py - seconds in an hour and in a day
print("Seconds in an hour:", 60 * 60)
print("Seconds in a day:", 24 * 60 * 60)
```

Save it as `seconds.py`, open a terminal in the same folder and type `python seconds.py`, or open it in IDLE and press F5. Output:

```text
Seconds in an hour: 3600
Seconds in a day: 86400
```

Whichever way you choose, Python compiles the source code to bytecode, and the PVM runs it.

**Q14.** Marking points:

- (a) Diagnosis: Python not in PATH (Windows Store shortcut opens); fix: use `py`, or add Python to PATH (Route B: Modify and add to environment variables; Route A: use `py`, which always works), reopen terminal, check `python --version` (3)
- (b) Diagnosis: script contains bare expressions; script mode does not echo values; fix: use `print()` (2)
- (c) Advice against Python 2.7: end of life 1 Jan 2020, no security fixes, not backward compatible (`print` statement, `7 / 2`), libraries dropped it; install current Python 3 (3)
- (d) Offline help: `help(round)`, `dir()`, `pydoc`, docstrings; docs.python.org for full detail when online (2)

Model answer: (a) When students type `python` and the Microsoft Store opens, Windows cannot find Python in PATH, the list of folders it searches for commands. Windows then opens the Store page as a shortcut. Python was probably installed without adding it to PATH. I would first test `py --version`; if it shows a version, Python is installed and the students can use `py` at once. For a permanent fix, I would add Python to PATH on each affected computer: with the traditional installer, run it again, choose *Modify* and add Python to the environment variables; with the install manager, students can simply use the `py` command, which always works. Then I would reopen the terminal and confirm with `python --version`.

(b) A script that runs without error but shows nothing almost certainly contains only expressions, such as `12 * 4500`. In interactive mode, Python shows the value of an expression automatically, but in script mode it does not. I would advise the student to put each result inside `print()`, for example `print(12 * 4500)`, which shows `54000`.

(c) I would advise strongly against Python 2.7. Python 2 reached its end of life on 1 January 2020, so it receives no bug or security fixes, and modern libraries have dropped support for it. Python 3 is not backward compatible with Python 2: for example, `print "Hi"` is a SyntaxError in Python 3, and `7 / 2` gives `3.5` in Python 3 but `3` in Python 2. Students who learn Python 2 would learn outdated rules and their code would fail on current systems. The lab should install the latest stable Python 3 from python.org, and the senior's notes should be checked against the current documentation.

(d) Python's built-in documentation works without the internet. In interactive mode, the student types `help(round)` to see its docstring: how to call it and what it returns. `dir()` lists the names available in a module, for example `dir(math)` after `import math`. From the terminal, `python -m pydoc round` shows the same text. When the internet is available, docs.python.org gives the complete explanation, for example that `round()` rounds exact halves to the even number, so `round(6.5)` gives `6`.

## Further reading
- W. J. Chun, *Core Python Programming* (2nd Edition, Prentice Hall; the 3rd edition, *Core Python Applications Programming*, covers advanced topics only): the opening chapter on getting started with Python, its features, history and comparison with other languages.
- Allen Downey, *Think Python* (Green Tea Press): Chapter 1 ("The Way of the Program" in the 2nd edition), on what a program is, running Python and your first program.
- Kenneth A. Lambert, *Fundamentals of Python* (Cengage): the introductory chapter on computer science, getting started with Python, and running programs in the shell and in script mode.
- Ashok Namdev Kamthane, Amit Ashok Kamthane, *Programming and Problem Solving with Python* (McGraw Hill Education): the introductory chapters on Python, its features, installation and running Python programs.
- The official Python Tutorial at docs.python.org, sections "Whetting Your Appetite" and "Using the Python Interpreter".
