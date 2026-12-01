"""In-memory repository for student records."""

from .models import build_student


class StudentRepository:
    def __init__(self):
        self._students = []

    def list_all(self):
        return list(self._students)

    def find_by_name(self, name):
        search_name = name.lower()

        for student in self._students:
            if student["name"].lower() == search_name:
                return student

        return None

    def add(self, name, score):
        if self.find_by_name(name):
            raise ValueError(f"Student '{name}' already exists.")

        student = build_student(name, score)
        self._students.append(student)
        return student

    def clear(self):
        self._students.clear()