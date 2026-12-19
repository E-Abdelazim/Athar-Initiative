"""Read a CSV of student marks and print each student's average and letter grade."""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]


def letter_grade(average):
    """Turn an average (0-100) into a letter grade using the bands in SPEC.md."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def read_marks(row):
    """Return (marks, missing_count). Raise ValueError if a mark is not a number in 0-100."""
    marks = []
    missing = 0
    for col in MARK_COLUMNS:
        value = (row.get(col) or "").strip()
        if value == "":
            missing += 1
            continue
        try:
            mark = float(value)
        except ValueError:
            raise ValueError(f"invalid mark '{value}' in {col}")
        if not 0 <= mark <= 100:  # also rejects 'nan', because nan fails every comparison
            raise ValueError(f"invalid mark '{value}' in {col}")
        marks.append(mark)
    if not marks:
        raise ValueError("no marks at all")
    return marks, missing


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "marks.csv"
    with open(filename, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("No students found.")
        return

    for row in rows:
        label = f"{row['student_id']:<5} {row['name']:<16}"
        try:
            marks, missing = read_marks(row)
        except ValueError as error:
            print(f"{label} ERROR: {error}")
            continue
        average = round(sum(marks) / len(marks), 2)
        note = f"  ({missing} mark missing)" if missing == 1 else (f"  ({missing} marks missing)" if missing else "")
        print(f"{label} average {average:6.2f}  grade {letter_grade(average)}{note}")


if __name__ == "__main__":
    main()
