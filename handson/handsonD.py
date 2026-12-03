# Hands-On D: A Classroom of Student Dictionaries

# Step 1: Buat classroom
classroom = [
    {"name": "Alice", "score": 92, "passed": True},
    {"name": "Budi", "score": 68, "passed": False},
    {"name": "Charlie", "score": 85, "passed": True},
    {"name": "Diana", "score": 55, "passed": False},
    {"name": "Eko", "score": 97, "passed": True},
]

# Step 2: Akses siswa berdasarkan index
print(f"Name at index 2: {classroom[2]['name']}")
print(f"Score: {classroom[2]['score']}")

# Step 3: Loop nama dan score
print("\n=== Class Scores ===")
for student in classroom:
    print(f"{student['name']}: {student['score']}")

# Step 4: Tambahkan grade
for student in classroom:
    if student["score"] >= 90:
        student["grade"] = "A"
    elif student["score"] >= 75:
        student["grade"] = "B"
    elif student["score"] >= 60:
        student["grade"] = "C"
    else:
        student["grade"] = "F"

# Step 5: Laporan kelas
print("\n=== Class Report ===")
print(f"{'Name':<10} {'Score':<8} {'Grade':<7} {'Status'}")
print("-" * 38)
for student in classroom:
    status = "Passed" if student["passed"] else "Failed"
    print(
        f"{student['name']:<10} "
        f"{student['score']:<8} "
        f"{student['grade']:<7} "
        f"{status}"
    )

# Step 6: Hitung yang lulus
passed_count = 0
for student in classroom:
    if student["passed"]:
        passed_count += 1

print(f"\nPassed: {passed_count}/{len(classroom)}")