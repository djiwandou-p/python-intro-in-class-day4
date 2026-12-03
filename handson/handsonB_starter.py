# Part B: Student Score Analyser
# Complete the TODO sections

scores = [85, 92, 78, 55, 95, 67, 88, 73, 91, 60]

print("=== Student Score Report ===")
print(f"Total students: {len(scores)}")

# Step 2: Highest and lowest
# TODO: print the highest score using max()
# TODO: print the lowest score using min()

# Step 3: Average
# TODO: calculate and print the average, rounded to 2 decimal places

# Step 4: Scores above 75
print("\nScores above 75:")
# TODO: loop through scores and print each score that is > 75
#       format:   85

# Step 5 + 6: Count and pass rate
passing_count = 0
# TODO: loop through scores again, increment passing_count for each score > 75
print(f"\nStudents above 75: {passing_count} out of {len(scores)}")

# TODO: calculate pass_rate as (passing_count / len(scores)) * 100
# TODO: print the pass rate rounded to 1 decimal place with a % sign