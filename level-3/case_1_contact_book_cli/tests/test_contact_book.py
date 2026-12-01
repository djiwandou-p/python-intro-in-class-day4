import sys
from pathlib import Path

import pytest

CURRENT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(CURRENT_DIR))

from contact_book.models import ContactNotFoundError, ValidationError
from contact_book.repository import ContactRepository
from contact_book.service import ContactService


@pytest.fixture
def repository(tmp_path):
    return ContactRepository(storage_path=tmp_path / "contacts.json")


@pytest.fixture
def service(repository):
    return ContactService(repository=repository)


def test_add_contact(service):
    contact = service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    assert contact["name"] == "Alice Wong"
    assert contact["email"] == "alice@email.com"
    assert len(service.list_contacts()) == 1


def test_add_contact_normalizes_email(service):
    contact = service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "ALICE@EMAIL.COM",
    )

    assert contact["email"] == "alice@email.com"


def test_add_duplicate_email_is_rejected(service):
    service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    with pytest.raises(ValueError):
        service.add_contact(
            "Alice Duplicate",
            "+62-812-9999",
            "alice@email.com",
        )


def test_invalid_email_is_rejected(service):
    with pytest.raises(ValidationError):
        service.add_contact(
            "Alice Wong",
            "+62-812-1234",
            "invalid-email",
        )


def test_find_contact_is_case_insensitive(service):
    service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    contact = service.find_contact("alice wong")

    assert contact["name"] == "Alice Wong"


def test_find_missing_contact_raises_error(service):
    with pytest.raises(ContactNotFoundError):
        service.find_contact("Unknown Person")


def test_update_contact(service):
    service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    updated_contact = service.update_contact(
        "alice@email.com",
        phone="+62-812-9999",
    )

    assert updated_contact["phone"] == "+62-812-9999"


def test_delete_contact(service):
    service.add_contact(
        "Alice Wong",
        "+62-812-1234",
        "alice@email.com",
    )

    deleted_contact = service.delete_contact("alice@email.com")

    assert deleted_contact["name"] == "Alice Wong"
    assert service.list_contacts() == []