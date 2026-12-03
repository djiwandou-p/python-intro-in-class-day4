# Part C: Working with a Student Dictionary
# Build this step by step

# Step 1: Create the student dictionary
student = {
    "name": "Budi",
    "score": 76,
    "grade": "B",
    "passed": True
}

# Step 2: Access fields
# TODO: print student's name with label "Name:"
# TODO: print student's score with label "Score:"
# TODO: use .get() to safely access "phone" — print "N/A" as the default

# Step 3: Update and add
# TODO: change score to 82
# TODO: add key "email" with value "budi@school.com"
# TODO: print the full dictionary to verify changes

# Step 4: Loop with .items()
print("\nAll student data:")
# TODO: loop through student.items() and print each key and value
# Expected format:   name: Budi

# Step 5: Safe key check
# TODO: check if "phone" is in student — print "Phone available" or "No phone on file"

# Step 6: Formatted profile
print("\n--- Student Profile ---")
# TODO: print a formatted profile using f-strings:
# Name  : Budi
# Score : 82
# Grade : B
# Email : budi@school.com
# Passed: True