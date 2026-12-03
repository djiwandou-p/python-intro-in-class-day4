# Hands-On B: Student Score Analyser

scores = [85, 92, 78, 55, 95, 67, 88, 73, 91, 60]

print("=== Student Score Report ===")
print(f"Total students: {len(scores)}")

# Step 2: Tertinggi dan terendah
print(f"Highest score: {max(scores)}")
print(f"Lowest score: {min(scores)}")

# Step 3: Rata-rata
average = sum(scores) / len(scores)
print(f"Average score: {average:.2f}")

# Step 4: Nilai di atas 75
print("\nScores above 75:")
for score in scores:
    if score > 75:
        print(score)

# Step 5: Hitung jumlah nilai di atas 75
passing_count = 0
for score in scores:
    if score > 75:
        passing_count += 1

print(f"\nStudents above 75: {passing_count} out of {len(scores)}")

# Step 6: Pass rate
pass_rate = (passing_count / len(scores)) * 100
print(f"Pass rate: {pass_rate:.1f}%")