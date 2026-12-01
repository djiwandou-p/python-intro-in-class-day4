import sys
from pathlib import Path

import pytest

CURRENT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(CURRENT_DIR))

from solution import (
    add_grade_and_status,
    class_statistics,
    determine_grade,
    find_student,
    validate_student,
    ValidationError,
)


def test_determine_grade_boundaries():
    assert determine_grade(100) == "A"
    assert determine_grade(90) == "A"
    assert determine_grade(89) == "B"
    assert determine_grade(75) == "B"
    assert determine_grade(74) == "C"
    assert determine_grade(60) == "C"
    assert determine_grade(59) == "F"
    assert determine_grade(0) == "F"


def test_validate_student_returns_clean_data():
    student = validate_student({"name": "  Alice  ", "score": 90})

    assert student == {"name": "Alice", "score": 90}


def test_validate_student_rejects_invalid_score():
    with pytest.raises(ValidationError):
        validate_student({"name": "Alice", "score": 101})


def test_validate_student_rejects_empty_name():
    with pytest.raises(ValidationError):
        validate_student({"name": "   ", "score": 90})


def test_add_grade_and_status_adds_fields():
    students = [{"name": "Alice", "score": 92}]

    add_grade_and_status(students)

    assert students[0]["grade"] == "A"
    assert students[0]["passed"] is True


def test_find_student_is_case_insensitive():
    students = [{"name": "Alice", "score": 92}]

    assert find_student(students, "alice") == students[0]
    assert find_student(students, "ALICE") == students[0]
    assert find_student(students, "Bob") is None


def test_class_statistics():
    students = [
        {"name": "Alice", "score": 90, "passed": True},
        {"name": "Budi", "score": 70, "passed": False},
    ]

    statistics = class_statistics(students)

    assert statistics["highest"] == 90
    assert statistics["lowest"] == 70
    assert statistics["average"] == 80.0
    assert statistics["pass_rate"] == 50.0


def test_class_statistics_rejects_empty_list():
    with pytest.raises(ValueError):
        class_statistics([])