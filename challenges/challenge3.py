# Challenge 3: Sort a list of dicts by a given key


def sort_by(records, key, descending=False):
    """Return a NEW list sorted by records[i][key]."""
    if records and key not in records[0]:
        raise KeyError(f"Key '{key}' not found in records.")

    return sorted(
        records,
        key=lambda record: record[key],
        reverse=descending,
    )


if __name__ == "__main__":
    students = [
        {"name": "Alice", "score": 92},
        {"name": "Budi", "score": 68},
        {"name": "Charlie", "score": 85},
    ]

    print(sort_by(students, "score"))
    # Budi 68, Charlie 85, Alice 92

    print(sort_by(students, "score", descending=True))
    # Alice 92, Charlie 85, Budi 68

    print(sort_by(students, "name"))
    # urut alfabet

    print(students)  # urutan asli tidak berubah