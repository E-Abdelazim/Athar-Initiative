# SPEC: Student Grades Script

## What it does
`grades.py` reads a CSV file of student marks and prints, for each student,
their average mark and a letter grade.

**Input:** a CSV file (default `marks.csv`) with the header
`student_id,name,quiz,midterm,assignment,final`. Each mark is a number from 0 to 100.

**Output:** one line per student, for example:
`S001  Ahmed Hassan     average  91.25  grade A`

The average is the plain mean of the four marks (all equal weight), rounded to 2 decimals.

## Grade bands
| Average        | Grade |
|----------------|-------|
| 90 and above   | A     |
| 80 to 89.99    | B     |
| 70 to 79.99    | C     |
| 60 to 69.99    | D     |
| below 60       | F     |

## Edge cases
1. **Empty file** (no file content, or only the header): print `No students found.` and stop. No crash.
2. **Missing mark** (an empty cell): average only the marks that exist, and add a note `(1 mark missing)` to that line.
3. **Mark above 100** (or below 0, or not a number): do not grade that student. Print
   `S008  Laila Samir  ERROR: invalid mark '105' in assignment` and carry on with the next student.

## Five checks that show it works
1. Ahmed Hassan (92, 88, 95, 90) gets average 91.25 and grade A.
2. Hassan Tarek (40, 52, 45, 38) gets average 43.75 and grade F.
3. Salma Mostafa (missing midterm) gets average 76.00, grade C, with the note `(1 mark missing)`.
4. Laila Samir (assignment = 105) gets an ERROR line, and the script still prints the students after her.
5. Running on a file with only the header prints `No students found.`
