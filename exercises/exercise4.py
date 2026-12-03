# Exercise 4: Find the student with the highest score


def find_top_student(students):
    """Return the student dict with the highest score.
    Return None if the list is empty."""
    if not students:
        return None

    top_student = students[0]

    for student in students:
        if student["score"] > top_student["score"]:
            top_student = student

    return top_student


if __name__ == "__main__":
    students = [
        {"name": "Alice", "score": 92},
        {"name": "Budi", "score": 68},
        {"name": "Charlie", "score": 85},
        {"name": "Diana", "score": 55},
        {"name": "Eko", "score": 97},
    ]

    top = find_top_student(students)
    print(f"Top student: {top['name']} with score {top['score']}")

    print(find_top_student([]))  # None