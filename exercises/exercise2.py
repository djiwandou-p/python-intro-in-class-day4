# Exercise 2: Filter scores above a threshold


def scores_above(scores, threshold):
    """Return a new list containing scores greater than threshold."""
    result = []

    for score in scores:
        if score > threshold:
            result.append(score)

    return result


if __name__ == "__main__":
    scores = [85, 92, 78, 55, 95, 67, 88, 73, 91, 60]

    print(scores_above(scores, 75))   # [85, 92, 78, 95, 88, 91]
    print(scores_above(scores, 90))   # [92, 95, 91]
    print(scores_above(scores, 100))  # []