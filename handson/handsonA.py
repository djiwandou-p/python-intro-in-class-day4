# Hands-On A: Building the Student Score List

# Step 1: Buat list scores
scores = [72, 88, 95, 61, 79, 83]

# Step 2: Akses elemen
print(f"First: {scores[0]}")
print(f"Last: {scores[-1]}")
print(f"Third: {scores[2]}")

# Step 3: Slicing
print(f"First 3: {scores[:3]}")
print(f"Last 3: {scores[-3:]}")

# Step 4: Modifikasi list
scores.append(90)
print(f"After append: {scores}")

scores.remove(61)
print(f"After remove: {scores}")

# Step 5: Sort dan ringkasan
scores.sort()
print()
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
print(f"Average: {sum(scores) / len(scores):.1f}")

# Step 6: Ranking dengan enumerate
print()
for index, score in enumerate(scores):
    print(f"Rank {index + 1}: {score}")