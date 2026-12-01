# Case 1: Student Registry
# Tujuan: mengelola data siswa menggunakan list of dictionaries.

registry = [
    {"name": "Alice", "score": 92},
    {"name": "Budi", "score": 68},
    {"name": "Charlie", "score": 85},
    {"name": "Diana", "score": 55},
    {"name": "Eko", "score": 97},
    {"name": "Farah", "score": 74},
]


def validate_student(student):
    """Validasi nama dan score siswa."""
    # TODO:
    pass


def add_grade_and_status(students):
    """Menambahkan grade dan status lulus ke setiap siswa."""
    # TODO:
    pass


def find_student(students, name):
    """Mencari siswa berdasarkan nama secara case-insensitive."""
    # TODO:
    pass


def class_statistics(students):
    """Menghitung statistik kelas."""
    # TODO:
    pass


def print_report(students):
    """Menampilkan laporan kelas."""
    # TODO:
    pass


if __name__ == "__main__":
    add_grade_and_status(registry)
    print_report(registry)

    statistics = class_statistics(registry)
    print(statistics)

    student = find_student(registry, "eko")
    print(student)