import database


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Contact Book" in response.data


def test_contacts_page(client):
    response = client.get("/contacts")

    assert response.status_code == 200


def test_add_contact(client, database_path):
    response = client.post("/contacts", data={
        "first_name": "David",
        "last_name": "Brown",
        "email": "david@example.com",
        "phone": "08011112222"
    })

    assert response.status_code == 302

    contacts = database.get_all_contacts()

    assert len(contacts) == 1
    assert contacts[0]["first_name"] == "David"


def test_add_contact_with_missing_required_field(client, database_path):
    response = client.post("/contacts", data={
        "first_name": "David",
        "last_name": "",
        "email": "david@example.com",
        "phone": "08011112222"
    })

    assert response.status_code == 302
    assert database.get_all_contacts() == []


def test_edit_contact(client, database_path):
    contact_id = database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    response = client.get(f"/edit/{contact_id}")

    assert response.status_code == 200

    response = client.post(f"/edit/{contact_id}", data={
        "first_name": "David",
        "last_name": "Wilson",
        "email": "david.w@example.com",
        "phone": "08033334444"
    })

    assert response.status_code == 302

    contact = database.get_contact(contact_id)

    assert contact["last_name"] == "Wilson"
    assert contact["email"] == "david.w@example.com"


def test_edit_nonexistent_contact(client, database_path):
    response = client.get("/edit/999")

    assert response.status_code == 302


def test_delete_contact(client, database_path):
    contact_id = database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    response = client.post(f"/delete/{contact_id}")

    assert response.status_code == 302
    assert database.get_contact(contact_id) is None


def test_about_page(client):
    response = client.get("/About")

    assert response.status_code == 200


def test_delete_contact_rejects_get_request(client, database_path):
    contact_id = database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    response = client.get(f"/delete/{contact_id}")

    assert response.status_code == 405
    assert database.get_contact(contact_id) is not None


def test_invalid_edit_preserves_existing_contact(client, database_path):
    contact_id = database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    response = client.post(f"/edit/{contact_id}", data={
        "first_name": "David",
        "last_name": "",
        "email": "david@example.com",
        "phone": "08011112222"
    })

    contact = database.get_contact(contact_id)

    assert response.status_code == 200
    assert b"Please complete all required fields." in response.data
    assert contact["last_name"] == "Brown"


def test_home_page_displays_saved_contact(client, database_path):
    database.add_contact(
        "David", "Brown", "david@example.com", "08011112222"
    )

    response = client.get("/")

    assert response.status_code == 200
    assert b"David" in response.data
    assert b"Brown" in response.data
    assert b"david@example.com" in response.data
    assert b"08011112222" in response.data
