"""Business logic for Student Analytics API."""

from .models import ValidationError
from .repository import StudentRepository


class StudentService:
    def __init__(self, repository=None):
        self.repository = repository or StudentRepository()

    def add_student(self, data):
        student = self.repository.add(
            data.get("name"),
            data.get("score"),
        )

        return student

    def list_students(self):
        return self.repository.list_all()

    def get_student(self, name):
        student = self.repository.find_by_name(name)

        if student is None:
            raise LookupError(f"Student '{name}' not found.")

        return student

    def get_statistics(self, passing_score=75):
        students = self.repository.list_all()

        if not students:
            raise ValidationError("No students available for statistics.")

        scores = [student["score"] for student in students]
        passing_students = [
            student for student in students
            if student["score"] >= passing_score
        ]

        return {
            "total_students": len(students),
            "highest": max(scores),
            "lowest": min(scores),
            "average": round(sum(scores) / len(scores), 2),
            "passing_count": len(passing_students),
            "pass_rate": round(
                len(passing_students) / len(students) * 100,
                1,
            ),
        }