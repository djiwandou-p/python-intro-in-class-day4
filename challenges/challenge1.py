# Challenge 1: Group students by grade


def determine_grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    return "F"


def group_by_grade(students):
    """Return {grade: [student names]} for grades A, B, C, F."""
    groups = {"A": [], "B": [], "C": [], "F": []}

    for student in students:
        grade = student.get("grade") or determine_grade(student["score"])
        groups[grade].append(student["name"])

    return groups


if __name__ == "__main__":
    students = [
        {"name": "Alice", "score": 92},
        {"name": "Budi", "score": 68},
        {"name": "Charlie", "score": 85},
        {"name": "Diana", "score": 55},
        {"name": "Eko", "score": 97},
        {"name": "Farah", "score": 74},
    ]

    result = group_by_grade(students)
    for grade, names in result.items():
        print(f"{grade}: {names}")
    # A: ['Alice', 'Eko']
    # B: ['Charlie']
    # C: ['Budi', 'Farah']
    # F: ['Diana']