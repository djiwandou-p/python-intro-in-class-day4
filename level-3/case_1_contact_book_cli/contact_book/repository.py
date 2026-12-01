"""Storage layer for Contact Book."""

import json
from pathlib import Path
from .models import ContactNotFoundError, validate_contact_data


class ContactRepository:
    def __init__(self, storage_path="contacts.json"):
        self.storage_path = Path(storage_path)
        self.contacts = self._load_contacts()

    def _load_contacts(self):
        if not self.storage_path.exists():
            return []

        try:
            with self.storage_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

        return data if isinstance(data, list) else []

    def _save_contacts(self):
        with self.storage_path.open("w", encoding="utf-8") as file:
            json.dump(self.contacts, file, indent=2, ensure_ascii=False)

    def find_by_email(self, email):
        normalized_email = email.lower()

        for contact in self.contacts:
            if contact["email"].lower() == normalized_email:
                return contact

        return None

    def find_by_name(self, name):
        search_name = name.lower()

        for contact in self.contacts:
            if contact["name"].lower() == search_name:
                return contact

        return None

    def add(self, contact):
        self.contacts.append(contact)
        self._save_contacts()
        return contact

    def update(self, email, updated_data):
        contact = self.find_by_email(email)

        if contact is None:
            raise ContactNotFoundError(f"Contact with email '{email}' not found.")

        contact.update(updated_data)
        self._save_contacts()
        return contact

    def delete(self, email):
        contact = self.find_by_email(email)

        if contact is None:
            raise ContactNotFoundError(f"Contact with email '{email}' not found.")

        self.contacts.remove(contact)
        self._save_contacts()
        return contact

    def list_all(self):
        return list(self.contacts)