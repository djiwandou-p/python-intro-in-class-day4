# Hands-On C: Working with a Student Dictionary

# Step 1: Buat dictionary
student = {
    "name": "Budi",
    "score": 76,
    "grade": "B",
    "passed": True,
}

# Step 2: Akses field
print(f"Name: {student['name']}")
print(f"Score: {student['score']}")
print(f"Phone: {student.get('phone', 'N/A')}")

# Step 3: Update dan tambah key
student["score"] = 82
student["email"] = "budi@school.com"
print(f"Full dict: {student}")

# Step 4: Loop dengan .items()
print("\nAll student data:")
for key, value in student.items():
    print(f"{key}: {value}")

# Step 5: Cek key dengan operator in
print()
if "phone" in student:
    print("Phone available")
else:
    print("No phone on file")

# Step 6: Profil terformat
print("\n--- Student Profile ---")
print(f"{'Name':<6}: {student['name']}")
print(f"{'Score':<6}: {student['score']}")
print(f"{'Grade':<6}: {student['grade']}")
print(f"{'Email':<6}: {student['email']}")
print(f"{'Passed':<6}: {student['passed']}")