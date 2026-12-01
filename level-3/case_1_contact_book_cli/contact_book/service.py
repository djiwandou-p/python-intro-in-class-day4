"""Business logic for Contact Book."""

from .models import ContactNotFoundError, validate_contact_data
from .repository import ContactRepository


class ContactService:
    def __init__(self, repository=None):
        self.repository = repository or ContactRepository()

    def add_contact(self, name, phone, email):
        contact = validate_contact_data(name, phone, email)

        if self.repository.find_by_email(contact["email"]):
            raise ValueError("A contact with this email already exists.")

        return self.repository.add(contact)

    def find_contact(self, name):
        contact = self.repository.find_by_name(name)

        if contact is None:
            raise ContactNotFoundError(f"Contact '{name}' not found.")

        return contact

    def update_contact(self, email, name=None, phone=None):
        updated_data = {}

        if name is not None:
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Name must be a non-empty string.")
            updated_data["name"] = name.strip()

        if phone is not None:
            if not isinstance(phone, str) or not phone.strip():
                raise ValueError("Phone must be a non-empty string.")
            updated_data["phone"] = phone.strip()

        if not updated_data:
            raise ValueError("At least one field must be provided to update.")

        return self.repository.update(email, updated_data)

    def delete_contact(self, email):
        return self.repository.delete(email)

    def list_contacts(self):
        return self.repository.list_all()