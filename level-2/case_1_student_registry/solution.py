# Case 1: Student Registry - Solution

registry = [
    {"name": "Alice", "score": 92},
    {"name": "Budi", "score": 68},
    {"name": "Charlie", "score": 85},
    {"name": "Diana", "score": 55},
    {"name": "Eko", "score": 97},
    {"name": "Farah", "score": 74},
]


class ValidationError(ValueError):
    pass


def validate_student(student):
    if not isinstance(student, dict):
        raise ValidationError("Student must be a dictionary.")

    name = student.get("name")
    score = student.get("score")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Student name must be a non-empty string.")

    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValidationError("Score must be a number.")

    if not 0 <= score <= 100:
        raise ValidationError("Score must be between 0 and 100.")

    return {
        "name": name.strip(),
        "score": score,
    }


def determine_grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    return "F"


def add_grade_and_status(students):
    for student in students:
        validated = validate_student(student)
        score = validated["score"]

        student["name"] = validated["name"]
        student["grade"] = determine_grade(score)
        student["passed"] = score >= 75

    return students


def find_student(students, name):
    search_name = name.lower()

    for student in students:
        if student["name"].lower() == search_name:
            return student

    return None


def class_statistics(students):
    if not students:
        raise ValueError("Cannot calculate statistics for an empty class.")

    scores = [student["score"] for student in students]
    passing_students = [
        student for student in students
        if student.get("passed", False)
    ]

    return {
        "highest": max(scores),
        "lowest": min(scores),
        "average": round(sum(scores) / len(scores), 2),
        "pass_rate": round(len(passing_students) / len(students) * 100, 1),
    }


def print_report(students):
    print("\n=== Class Report ===")
    print(f"{'Name':<10} {'Score':<8} {'Grade':<7} {'Status'}")
    print("-" * 38)

    for student in students:
        status = "Passed" if student.get("passed", False) else "Failed"

        print(
            f"{student['name']:<10} "
            f"{student['score']:<8} "
            f"{student['grade']:<7} "
            f"{status}"
        )


if __name__ == "__main__":
    add_grade_and_status(registry)
    print_report(registry)

    statistics = class_statistics(registry)
    print("\n=== Class Statistics ===")

    for key, value in statistics.items():
        print(f"{key.capitalize()}: {value}")

    student = find_student(registry, "eko")

    if student:
        print(
            f"\nFound: {student['name']} - "
            f"Score: {student['score']}, "
            f"Grade: {student['grade']}"
        )
    else:
        print("\nStudent not found.")