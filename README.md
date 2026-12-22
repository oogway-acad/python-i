# Introduction to Programming (BT101CO)

Notes for first-year computer students who have never written code. All code is Python 3 with the standard library only. The next course is Python Programming II.

**Class:** Bachelor's (Computer), Year I, Semester I  
**Length:** 7 units, 45 theory hours

## Files

| File | For | What it is |
|---|---|---|
| Student Notes: [PDF](<Introduction to Programming - Student Notes.pdf>), [Word](<Introduction to Programming - Student Notes.docx>) | Students | All units, with worked examples and practice questions. Answers are at the end of each unit. |
| Teacher Guide: [PDF](<Introduction to Programming - Teacher Guide.pdf>), [Word](<Introduction to Programming - Teacher Guide.docx>) | Teacher only | A plan for each session. |
| [interactive/](<interactive>) | Students and teacher | Pages that open in a web browser and work offline. |

## Giving the notes to students

Share the Student Notes PDF and the whole `interactive` folder together, and keep them side by side. The orange **Interactive** boxes in the notes link to that folder, so the links do not work without it. If a link does not open, open the file named beside it.

## Units and interactive pages

| Unit | Hours | Interactive pages |
|---|---|---|
| 1. Introduction to Python | 4 | – |
| 2. Data Types, Input/ Output | 5 | [Names and values](<interactive/names-and-values.html>) |
| 3. Operators | 3 | [Operator order, step by step](<interactive/operator-precedence.html>)<br>[Bitwise operators on bits](<interactive/bitwise-operators.html>) |
| 4. Control Statements | 7 | [Loop tracer](<interactive/loop-tracer.html>) |
| 5. Functions and Lists | 9 | [Function calls and scope](<interactive/function-scope.html>)<br>[List indexing and slicing](<interactive/list-slicing.html>) |
| 6. Tuples, Sets and Dictionaries | 9 | [Set operations](<interactive/set-operations.html>)<br>[Walking through a nested dictionary](<interactive/nested-dictionary.html>) |
| 7. Files | 8 | [The file pointer: read, write, seek, tell](<interactive/file-pointer.html>) |

## Good to know

- For Chun's *Core Python Programming*, the notes cite the 2nd edition, not the 3rd edition the syllabus lists. The 3rd edition is a different book that covers advanced topics only.

## Changing the notes

Edit the source files, not the Word or PDF files: the next build replaces those.

- `units/unit-NN.md`: the notes and answers for one unit
- `teacher/unit-NN.md`: the teacher guide for one unit
- `course.json`: the course details and settings

Then run these from this folder (the example checks Unit 1):

```bash
python3 units/unit-01.verify.py   # check the examples and answers
python3 ~/.agents/skills/syllabus-to-notes/scripts/check_unit.py course.json 1
python3 ~/.agents/skills/syllabus-to-notes/scripts/build.py course.json
```

These commands need the `syllabus-to-notes` skill, so they work only on a computer that has it.
