# REVIEW: Problems and doubts in the AI-generated code

The script was built by an AI coding agent in small steps (see the git history).
I ran it after each step and read every change. These are the three things I found.

## 1. Wrong result: the first version crashed on a missing mark
- **What it is:** In step 2 the agent wrote `float(row[col])` for every mark. Salma Mostafa
  (S006) has an empty midterm cell, so the script stopped with
  `ValueError: could not convert string to float: ''`. Every student after her
  (S007 to S010) got no result at all.
- **Why it matters:** One empty cell in a real class list would stop the whole report.
  The spec listed "missing mark" as an edge case, but the agent's first version ignored it.
- **How I checked:** I ran `python grades.py marks.csv` after step 2 and saw the traceback
  after S005. After step 3 I ran it again and S006 now prints
  `average 76.00 grade C (1 mark missing)`, and S007 to S010 print too.

## 2. Silent assumption: a missing mark is skipped, not counted as zero
- **What it is:** For a missing mark the code averages only the marks that exist.
  For Salma: (72 + 80 + 76) / 3 = **76.00, grade C**. If the missing midterm counted as 0,
  she would get (72 + 0 + 80 + 76) / 4 = **57.00, grade F**.
- **Why it matters:** The same data gives two very different grades. A student who skipped
  the midterm could get a better grade than one who took it and did badly. This is a
  policy decision a teacher must make, not the AI.
- **How I checked:** I worked out both averages by hand and compared with the output.
  I kept "skip the missing mark" because that is what SPEC.md says, and the script prints
  a note so the reader can see a mark was missing.

## 3. Doubt: rounding happens before grading, and `float()` accepts strange text
- **What it is (a):** The code rounds the average to 2 decimals, then picks the grade.
  A student with 89.99, 90, 90, 90 has a true average of 89.9975. It is rounded to 90.00,
  so the student gets an **A**, but SPEC.md says "80 to 89.99 is B". The spec did not
  say what to do in this gap, and the agent chose without asking.
- **What it is (b):** Python's `float()` accepts text like `nan`, `inf` and `1e2`.
  A simple check such as `if mark < 0 or mark > 100` lets `nan` through, because `nan`
  fails every comparison, and the student would get average `nan` and grade F.
  The final code uses `if not 0 <= mark <= 100`, which does reject `nan`.
- **Why it matters:** Edge values near a grade boundary decide real grades, and hidden
  behaviour of a built-in function can let bad data in without any error.
- **How I checked:** I made `tests/odd_values.csv` with `nan`, `abc`, `-5`, an all-empty row
  and the 89.99 row, and ran `python grades.py tests/odd_values.csv`. Output:
  `nan`, `abc` and `-5` give ERROR lines, the empty row gives `ERROR: no marks at all`,
  and the 89.99 row gives `average 90.00 grade A`.

## Things I checked that were fine
- No made-up or outdated functions: `csv.DictReader`, `round`, `float` and f-strings
  are all standard Python 3.11 (checked in the official Python docs).
- The script is 64 lines, under the 100-line limit, and uses no extra libraries.
- Known limit: if the CSV header is wrong (for example `Name` instead of `name`),
  the script crashes with a `KeyError`. I left this out of scope.
