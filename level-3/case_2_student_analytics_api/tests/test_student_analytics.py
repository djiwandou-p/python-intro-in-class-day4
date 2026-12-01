import sys
from pathlib import Path

import pytest

CURRENT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(CURRENT_DIR))

from student_analytics.api import app
from student_analytics.models import ValidationError, build_student
from student_analytics.repository import StudentRepository
from student_analytics.service import StudentService


@pytest.fixture
def client():
    app.config["TESTING"] = True
    service = StudentService(repository=StudentRepository())
    app.config["SERVICE"] = service

    with app.test_client() as test_client:
        yield test_client


@pytest.fixture
def isolated_service():
    return StudentService(repository=StudentRepository())


def test_build_student_calculates_grade_and_status():
    student = build_student("Alice", 92)

    assert student["grade"] == "A"
    assert student["passed"] is True


def test_build_student_rejects_invalid_score():
    with pytest.raises(ValidationError):
        build_student("Alice", 101)


def test_add_student(isolated_service):
    student = isolated_service.add_student(
        {"name": "Alice", "score": 92}
    )

    assert student["name"] == "Alice"
    assert isolated_service.list_students() == [student]


def test_get_statistics(isolated_service):
    isolated_service.add_student({"name": "Alice", "score": 90})
    isolated_service.add_student({"name": "Budi", "score": 70})

    statistics = isolated_service.get_statistics()

    assert statistics["total_students"] == 2
    assert statistics["highest"] == 90
    assert statistics["lowest"] == 70
    assert statistics["average"] == 80.0
    assert statistics["pass_rate"] == 50.0


def test_get_statistics_rejects_empty_data(isolated_service):
    with pytest.raises(ValidationError):
        isolated_service.get_statistics()


def test_get_students_endpoint(client):
    response = client.get("/students")

    assert response.status_code == 200
    assert response.get_json() == []


def test_create_student_endpoint(client):
    response = client.post(
        "/students",
        json={"name": "Alice", "score": 92},
    )

    assert response.status_code == 201
    assert response.get_json()["grade"] == "A"


def test_create_student_with_invalid_score(client):
    response = client.post(
        "/students",
        json={"name": "Alice", "score": 150},
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_get_missing_student_endpoint(client):
    response = client.get("/students/Unknown")

    assert response.status_code == 404
    assert "error" in response.get_json()