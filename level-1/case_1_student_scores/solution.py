# Case 1: Student Scores - Solution

scores = [85, 92, 78, 55, 95, 67, 88, 73, 91, 60]


def analyze_scores(scores, passing_score=75):
    if not scores:
        raise ValueError("Scores list cannot be empty.")

    passing_scores = [
        score for score in scores
        if score >= passing_score
    ]

    return {
        "total": len(scores),
        "highest": max(scores),
        "lowest": min(scores),
        "average": round(sum(scores) / len(scores), 2),
        "passing_count": len(passing_scores),
        "pass_rate": round(len(passing_scores) / len(scores) * 100, 1),
    }


def print_report(statistics):
    print("=== Student Score Report ===")
    print(f"Total students: {statistics['total']}")
    print(f"Highest score: {statistics['highest']}")
    print(f"Lowest score: {statistics['lowest']}")
    print(f"Average score: {statistics['average']}")
    print(f"Passing students: {statistics['passing_count']}")
    print(f"Pass rate: {statistics['pass_rate']}%")


if __name__ == "__main__":
    statistics = analyze_scores(scores)
    print_report(statistics)