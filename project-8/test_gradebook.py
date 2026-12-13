"""
Tests for gradebook.py. These tests are correct - do not change them.
Use them in Part 8 of the lab (Testing panel -> Debug Test).
"""
from gradebook import (parse_score, quiz_average, course_average,
                       letter_grade, class_statistics, honor_roll)


def make_student(name="Test", midterm=80.0, final=80.0, homework=80.0,
                 quizzes=(80.0, 80.0, 80.0, 80.0, 80.0)):
    return {"name": name, "midterm": midterm, "final": final,
            "homework": homework, "quizzes": list(quizzes), "line": 0}


def test_parse_score_number():
    assert parse_score("88") == 88.0


def test_parse_score_blank_counts_as_zero():
    assert parse_score("") == 0.0


def test_quiz_average_drops_lowest():
    assert quiz_average([80, 90, 85, 100, 75]) == 88.75


def test_quiz_average_does_not_change_the_list():
    quizzes = [80, 90, 85, 100, 75]
    quiz_average(quizzes)
    assert quizzes == [80, 90, 85, 100, 75]


def test_course_average_ada():
    ada = make_student("Ada Lovelace", 92.0, 88.0, 95.0,
                       (80.0, 90.0, 85.0, 100.0, 75.0))
    assert course_average(ada) == 90.55


def test_course_average_is_repeatable():
    ada = make_student("Ada Lovelace", 92.0, 88.0, 95.0,
                       (80.0, 90.0, 85.0, 100.0, 75.0))
    assert course_average(ada) == course_average(ada)


def test_letter_grade_boundaries():
    assert letter_grade(90.0) == "A"
    assert letter_grade(89.99) == "B"
    assert letter_grade(80.0) == "B"
    assert letter_grade(70.0) == "C"
    assert letter_grade(60.0) == "D"
    assert letter_grade(59.99) == "F"


def test_class_statistics_average():
    students = [make_student("A", 90, 90, 90, (90,) * 5),
                make_student("B", 70, 70, 70, (70,) * 5)]
    class_avg, best, lowest = class_statistics(students)
    assert class_avg == 80.0
    assert best == ("A", 90.0)
    assert lowest == ("B", 70.0)


def test_class_statistics_empty_class():
    assert class_statistics([]) == (0.0, None, None)


def test_honor_roll_includes_exactly_90():
    students = [make_student("Ninety", 90, 90, 90, (90,) * 5),
                make_student("Eighty", 80, 80, 80, (80,) * 5)]
    assert honor_roll(students) == [("Ninety", 90.0)]
