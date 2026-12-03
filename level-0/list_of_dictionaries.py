classroom = [
    {"name": "Alice", "score": 92},
    {"name": "Budi", "score": 68},
]
# akses data
classroom[0]            # {'name': 'Alice', 'score': 92}
classroom[0]["name"]    # 'Alice'
classroom[-1]["score"]  # 68  (record terakhir)
classroom[0].get("email", "N/A")  # 'N/A' (aman jika key tidak ada)
len(classroom)          # 2   (jumlah record)

# loop ke semua record
for student in classroom:
    print(f"{student['name']}: {student['score']}")

for i, student in enumerate(classroom, start=1):
    print(f"Rank {i}: {student['name']}")

for student in classroom:
    for key, value in student.items():   # semua pasangan key-value
        print(key, value)

## Tambah data
# Tambah record baru
classroom.append({"name": "Charlie", "score": 85})
classroom.insert(0, {"name": "Zara", "score": 90})  # di posisi tertentu

# Tambah field baru ke satu record
classroom[0]["email"] = "zara@school.com"

# Tambah field baru ke semua record
for student in classroom:
    student["passed"] = student["score"] >= 75

## Ubah atau hapus data
# Ubah nilai (sintaks sama dengan menambah key)
classroom[1]["score"] = 75

# Hapus satu record berdasarkan index
removed = classroom.pop(0)

# Hapus satu field dari satu record
del classroom[0]["email"]
classroom[0].pop("passed", None)   # aman jika key tidak ada

# Hapus record berdasarkan kondisi: bangun list baru, jangan hapus saat loop
classroom = [s for s in classroom if s["score"] >= 70]

## Cari data
def find_student(students, name):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None

find_student(classroom, "alice")   # {'name': 'Alice', ...}
find_student(classroom, "Eve")     # None

any(s["name"] == "Budi" for s in classroom)   # True

# Filter data
passed = [s for s in classroom if s["score"] >= 75]
names_above_80 = [s["name"] for s in classroom if s["score"] > 80]

# Sorting data
by_score = sorted(classroom, key=lambda s: s["score"])
top_first = sorted(classroom, key=lambda s: s["score"], reverse=True)
classroom.sort(key=lambda s: s["name"])   # mengubah list asli

# Hitung dan rangkum
scores = [s["score"] for s in classroom]

print(max(scores))
print(min(scores))             # tertinggi, terendah
print(sum(scores) / len(scores))            # rata-rata
print(sum(1 for s in classroom if s["score"] >= 75))   # jumlah yang lulus

top = max(classroom, key=lambda s: s["score"])  # record dengan skor tertinggi

# Mengelompokkan
groups = {}
for s in classroom:
    grade = "A" if s["score"] >= 90 else "C"
    groups.setdefault(grade, []).append(s["name"])
# {'A': ['Alice'], 'C': ['Budi']}

# Ubah bentuk data 
# list of dict -> dict dengan nama sebagai key (lookup cepat)
by_name = {s["name"]: s for s in classroom}
by_name["Alice"]["score"]   # 92

# list of dict -> dua list terpisah
names = [s["name"] for s in classroom]

# list of dict <-> JSON
import json
text = json.dumps(classroom)    # string JSON
data = json.loads(text)         # kembali ke list of dict