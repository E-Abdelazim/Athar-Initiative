# Week 4 Lab: Student Grades Script

A small Python script that reads a CSV of student marks and prints each student's
average and letter grade. All data in `marks.csv` is made up (synthetic).

## Requirements
Python 3.11 or newer. No extra libraries.

## How to run
```
python grades.py marks.csv
```
(On some systems use `python3` instead of `python`.)

## Files
| File | What it is |
|------|------------|
| `SPEC.md` | What the script must do, grade bands, edge cases, five checks |
| `CLAUDE.md` | Rules file for the AI coding agent |
| `marks.csv` | Synthetic marks for 10 made-up students |
| `grades.py` | The script |
| `tests/header_only.csv` | Header with no students (edge case: empty file) |
| `tests/odd_values.csv` | Odd values: nan, text, negative, all marks missing |
| `REVIEW.md` | My review of the AI-generated code |

## Running the five checks from SPEC.md
```
python grades.py marks.csv               # checks 1 to 4
python grades.py tests/header_only.csv   # check 5: prints "No students found."
```
Expected output for `marks.csv`:
```
S001  Ahmed Hassan     average  91.25  grade A
S002  Mona Ali         average  78.75  grade C
S003  Youssef Ibrahim  average  65.75  grade D
S004  Nour Salem       average  89.50  grade B
S005  Omar Fathy       average  53.75  grade F
S006  Salma Mostafa    average  76.00  grade C  (1 mark missing)
S007  Karim Adel       average  83.75  grade B
S008  Laila Samir      ERROR: invalid mark '105' in assignment
S009  Hassan Tarek     average  43.75  grade F
S010  Dina Khaled      average  80.00  grade B
```
