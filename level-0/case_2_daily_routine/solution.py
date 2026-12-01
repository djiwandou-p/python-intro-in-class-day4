# Case 2: Daily Routine - Solution

activity = {
    "name": "Belajar Python",
    "time": "19:00",
    "done": False,
}

print("Nama kegiatan:", activity["name"])
print("Waktu kegiatan:", activity["time"])

activity["done"] = True
activity["location"] = "Rumah"

for key, value in activity.items():
    print(f"{key}: {value}")