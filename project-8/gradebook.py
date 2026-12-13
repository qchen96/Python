"""
CS661 Debugging Lab - gradebook.py

Reads grades.csv and prints a course report: each student's course
average and letter grade, class statistics, and the honor roll.

Grading policy (from the course syllabus):
  * Weights: homework 20%, quizzes 20%, midterm 25%, final exam 35%.
  * Quizzes: the lowest of the 5 quiz scores is dropped, the other 4 are averaged.
  * A missing (blank) score counts as 0.
  * Letter grades: A >= 90, B >= 80, C >= 70, D >= 60, otherwise F.
  * Honor roll: every student with an A, highest average first.

A teammate wrote this program in a hurry. It contains 8 bugs.
Follow the lab handout to find and fix them one at a time with the
VS Code debugger.
"""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "grades.csv"

# Percent weight of each grade category; the weights add up to 100.
WEIGHTS = { "midterm": 25, "final": 35,"homework": 20, "quizzes": 20}


def parse_score(text):
    """Convert one score from the CSV file to a float. A blank score counts as 0."""
    if text.strip()=="":
        return 0.0
    return float(text)


def load_students(path):
    """Read the CSV file and return a list of student dictionaries."""
    students = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_no, row in enumerate(reader, start=2):
            student = {
                "name": row["name"],
                "midterm": parse_score(row["midterm"]),
                "final": parse_score(row["final"]),
                "homework": parse_score(row["homework"]),
                "quizzes": [parse_score(row[f"q{i}"]) for i in range(1, 6)],
                "line": line_no,
            }
            students.append(student)
    return students

def quiz_average(quizzes):
    """Average of the quiz scores after dropping the lowest one."""
   #mutate: quizzes.remove(min(quizzes))
   # change to nonmutate
    drop_min =min(quizzes)
    return (sum(quizzes)-drop_min) / (len(quizzes)-1)


def course_average(student):
    """Weighted course average (0-100) of one student."""
    parts = {
        "midterm": student["midterm"],
        "final": student["final"],
        "homework": student["homework"],
        "quizzes": quiz_average(student["quizzes"]),
    }
    total = 0
    for score, weight in zip(parts.values(), WEIGHTS.values()):
        total += score * weight
    return total / 100

def letter_grade(avg):
    """Letter grade for a course average."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def class_statistics(students):
    """Return (class average, best student, lowest student).
    Each student is returned as a (name, average) pair.
    An empty class returns (0.0, None, None).
    """
    best = None
    lowest = None
    total = 0
    count = 0
    for student in students:
        avg = course_average(student)
        total += avg
        count += 1
        if best is None or avg > best[1]:
            best = (student["name"], avg)
        if lowest is None or avg < lowest[1]:
            lowest = (student["name"], avg)
    return total / count, best, lowest


def honor_roll(students):
    """Names and averages of all A students, highest average first."""
    honors = []
    for student in students:
        avg = course_average(student)
        if letter_grade(avg) == "A":
            honors.append((student["name"], avg))
    honors.sort(key=lambda pair: pair[1], reverse=True)
    return honors


def print_report(students):
    """Print the full course report."""
    print("CS661 COURSE REPORT")
    print("=" * 46)
    print(f"{'Student':<20}{'Quizzes':>8}{'Average':>10}{'Grade':>8}")
    for student in students:
        avg = course_average(student)
        letter = letter_grade(avg)
        print(f"{student['name']:<20}{len(student['quizzes']):>8}"
              f"{avg:>10.2f}{letter:>8}")
    print("-" * 46)

    class_avg, best, lowest = class_statistics(students)
    print(f"Class average: {class_avg:.2f}")
    print(f"Highest: {best[0]} ({best[1]:.2f})")
    print(f"Lowest:  {lowest[0]} ({lowest[1]:.2f})")
    print("-" * 46)

    print("Honor roll:")
    for rank, (name, avg) in enumerate(honor_roll(students), start=1):
        print(f"  {rank}. {name} ({avg:.2f})")


def main(): 
    students = load_students(DATA_FILE)
    print_report(students)


if __name__ == "__main__":
    main()
