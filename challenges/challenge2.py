# Challenge 2: Merge two contact books without duplicates
# Aturan duplikat: nama sama (case-insensitive, spasi pinggir diabaikan).


def normalize(name):
    return name.strip().lower()


def merge_contacts(list1, list2):
    """Merge two contact lists. Duplicates are matched by name.
    Entries from list1 win; empty fields are filled from list2."""
    merged = []
    index_by_name = {}

    for contact in list1 + list2:
        key = normalize(contact["name"])

        if key not in index_by_name:
            merged.append(dict(contact))  # salinan, data asli tidak berubah
            index_by_name[key] = len(merged) - 1
            continue

        existing = merged[index_by_name[key]]
        for field, value in contact.items():
            if not existing.get(field) and value:
                existing[field] = value

    return merged


if __name__ == "__main__":
    book_a = [
        {"name": "Alice Wong", "phone": "+62-812-1234", "email": ""},
        {"name": "Bob Tan", "phone": "+62-821-5678", "email": "bob@email.com"},
    ]
    book_b = [
        {"name": "alice wong ", "phone": "+62-999-0000", "email": "alice@email.com"},
        {"name": "Citra Dewi", "phone": "+62-857-1111", "email": "citra@email.com"},
    ]

    for contact in merge_contacts(book_a, book_b):
        print(contact)
    # Alice Wong: phone dari book_a, email dilengkapi dari book_b
    # Bob Tan
    # Citra Dewi