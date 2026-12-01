"""Command-line interface for Contact Book."""

from .models import ContactNotFoundError, ValidationError
from .service import ContactService


def print_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n=== Contact Book ===")
    print(f"{'Name':<20} {'Phone':<20} {'Email'}")
    print("-" * 65)

    for contact in contacts:
        print(
            f"{contact['name']:<20} "
            f"{contact['phone']:<20} "
            f"{contact['email']}"
        )


def run():
    service = ContactService()

    while True:
        print(
            "\nContact Book Menu\n"
            "1. Add contact\n"
            "2. Find contact\n"
            "3. List contacts\n"
            "4. Update contact\n"
            "5. Delete contact\n"
            "6. Exit"
        )

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Name: ")
                phone = input("Phone: ")
                email = input("Email: ")
                contact = service.add_contact(name, phone, email)
                print(f"Contact added: {contact['name']}")

            elif choice == "2":
                name = input("Name to find: ")
                contact = service.find_contact(name)
                print(
                    f"Found: {contact['name']} - "
                    f"Phone: {contact['phone']} - "
                    f"Email: {contact['email']}"
                )

            elif choice == "3":
                print_contacts(service.list_contacts())

            elif choice == "4":
                email = input("Email of contact to update: ")
                name = input("New name (leave blank to keep): ")
                phone = input("New phone (leave blank to keep): ")
                contact = service.update_contact(
                    email,
                    name=name or None,
                    phone=phone or None,
                )
                print(f"Contact updated: {contact['name']}")

            elif choice == "5":
                email = input("Email of contact to delete: ")
                contact = service.delete_contact(email)
                print(f"Contact deleted: {contact['name']}")

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Please choose 1-6.")

        except (ValidationError, ContactNotFoundError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run()