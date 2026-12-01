"""Data validation for Student Analytics API."""


class ValidationError(ValueError):
    """Raised when student data is invalid."""


def validate_student_data(data):
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object.")

    name = data.get("name")
    score = data.get("score")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Name must be a non-empty string.")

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


def build_student(name, score):
    validated = validate_student_data(
        {"name": name, "score": score}
    )

    return {
        **validated,
        "grade": determine_grade(validated["score"]),
        "passed": validated["score"] >= 75,
    }