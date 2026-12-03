# Part D: A Classroom of Student Dictionaries
# Follow along — this is the most important pattern of the lecture

# Step 1: Create the classroom list
classroom = [
    {"name": "Alice",   "score": 92, "passed": True},
    {"name": "Budi",    "score": 68, "passed": False},
    {"name": "Charlie", "score": 85, "passed": True},
    {"name": "Diana",   "score": 55, "passed": False},
    {"name": "Eko",     "score": 97, "passed": True},
]

# Step 2: Access a specific student
# TODO: print the name of the student at index 2
# TODO: print that student's score

# Step 3: Loop — display names and scores
print("=== Class Scores ===")
# TODO: loop through classroom and print each student's name and score
# Format: Alice: 92

# Step 4: Add grade field to each student
for student in classroom:
    # TODO: assign student["grade"] based on score:
    #   A if score >= 90, B if >= 75, C if >= 60, else F
    pass  # remove this line when you add the logic

# Step 5: Formatted class report
print("\n=== Class Report ===")
print(f"{'Name':<10} {'Score':<8} {'Grade':<7} {'Status'}")
print("-" * 38)
# TODO: loop and print each student in aligned columns
# Format: Alice      92       A       Passed

# Step 6: Count passing students
passed_count = 0
# TODO: loop and increment passed_count for students where passed == True
print(f"\nPassed: {passed_count}/{len(classroom)}")