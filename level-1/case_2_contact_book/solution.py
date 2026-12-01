# Case 2: Contact Book - Solution

contacts = []


def add_contact(contacts, name, phone, email):
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
    }

    contacts.append(contact)
    return contact


def find_contact(contacts, name):
    search_name = name.lower()

    for contact in contacts:
        if contact["name"].lower() == search_name:
            return contact

    return None


def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("=== Contact Book ===")
    print(f"{'Name':<15} {'Phone':<18} {'Email'}")
    print("-" * 55)

    for contact in contacts:
        print(
            f"{contact['name']:<15} "
            f"{contact['phone']:<18} "
            f"{contact['email']}"
        )


if __name__ == "__main__":
    add_contact(
        contacts,
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    add_contact(
        contacts,
        "Bob Tan",
        "+62-821-5678",
        "bob@email.com",
    )

    list_contacts(contacts)

    found = find_contact(contacts, "alice")
    if found:
        print(f"Found: {found['name']} - Phone: {found['phone']}")
    else:
        print("Contact not found.")

    not_found = find_contact(contacts, "Eve")
    if not_found:
        print(f"Found: {not_found['name']}")
    else:
        print("'Eve' not found in contacts.")