# Case 1: Shopping List - Solution

shopping_list = ["beras", "telur", "susu", "minyak goreng", "kopi"]

print("Barang pertama:", shopping_list[0])
print("Barang terakhir:", shopping_list[-1])

shopping_list.append("teh hijau")
print("Setelah ditambah:", shopping_list)

shopping_list.remove("susu")
print("Setelah dihapus:", shopping_list)

print("Semua barang:", shopping_list)
print("Jumlah barang:", len(shopping_list))