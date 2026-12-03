# Exercise: Contact Book

contacts = []  # list of contact dicts


def add_contact(contacts, name, phone, email):
    """Add a new contact dict to the contacts list."""
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
    }
    contacts.append(contact)
    return contact


def find_contact(contacts, name):
    """Return the contact dict matching name (case-insensitive).
    Return None if not found."""
    search_name = name.lower()

    for contact in contacts:
        if contact["name"].lower() == search_name:
            return contact

    return None


def list_contacts(contacts):
    """Print all contacts in a formatted table.
    Print 'No contacts found.' if the list is empty."""
    if not contacts:
        print("No contacts found.")
        return

    print("=== Contact Book ===")
    print(f"{'Name':<15} {'Phone':<15} {'Email'}")
    print()

    for contact in contacts:
        print(
            f"{contact['name']:<15} "
            f"{contact['phone']:<15} "
            f"{contact['email']}"
        )


# Demo
add_contact(contacts, "Alice Wong", "+62-812-1234", "alice@email.com")
add_contact(contacts, "Bob Tan", "+62-821-5678", "bob@email.com")

list_contacts(contacts)

found = find_contact(contacts, "alice wong")
print()
if found:
    print(f"Found: {found['name']} - Phone: {found['phone']}")
else:
    print("Contact not found.")

missing = find_contact(contacts, "Eve")
print()
if missing:
    print(f"Found: {missing['name']} - Phone: {missing['phone']}")
else:
    print("'Eve' not found in contacts.")