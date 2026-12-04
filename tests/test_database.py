import database


def test_add_and_get_contact(database_path):
    contact_id = database.add_contact(
        "Grace",
        "Johnson",
        "grace@example.com",
        "08012345678"
    )

    contact = database.get_contact(contact_id)

    assert contact is not None
    assert contact["first_name"] == "Grace"
    assert contact["last_name"] == "Johnson"
    assert contact["email"] == "grace@example.com"
    assert contact["phone"] == "08012345678"


def test_get_all_contacts(database_path):
    database.add_contact(
        "Grace", "Johnson", "grace@example.com", "08012345678"
    )

    database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    contacts = database.get_all_contacts()

    assert len(contacts) == 2
    assert contacts[0]["first_name"] == "David"
    assert contacts[1]["first_name"] == "Grace"


def test_update_contact(database_path):
    contact_id = database.add_contact(
        "Grace", "Johnson", "grace@example.com", "08012345678"
    )

    result = database.update_contact(
        contact_id,
        "Grace",
        "Williams",
        "grace.w@example.com",
        "08098765432"
    )

    contact = database.get_contact(contact_id)

    assert result is True
    assert contact["last_name"] == "Williams"
    assert contact["email"] == "grace.w@example.com"


def test_delete_contact(database_path):
    contact_id = database.add_contact(
        "Grace", "Johnson", "grace@example.com", "08012345678"
    )

    result = database.delete_contact(contact_id)

    assert result is True
    assert database.get_contact(contact_id) is None


def test_get_nonexistent_contact(database_path):
    contact = database.get_contact(999)

    assert contact is None


def test_update_nonexistent_contact(database_path):
    result = database.update_contact(
        999,
        "Grace",
        "Johnson",
        "grace@example.com",
        "08012345678"
    )

    assert result is False


def test_delete_nonexistent_contact(database_path):
    result = database.delete_contact(999)

    assert result is False
