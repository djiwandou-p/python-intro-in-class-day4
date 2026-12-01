"""Data models and validation for Contact Book."""

import re

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class ValidationError(ValueError):
    """Raised when contact data is invalid."""


class ContactNotFoundError(LookupError):
    """Raised when a contact cannot be found."""


def validate_contact_data(name, phone, email):
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Name must be a non-empty string.")

    if not isinstance(phone, str) or not phone.strip():
        raise ValidationError("Phone must be a non-empty string.")

    if not isinstance(email, str) or not EMAIL_PATTERN.fullmatch(email.strip()):
        raise ValidationError("Email format is invalid.")

    return {
        "name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip().lower(),
    }