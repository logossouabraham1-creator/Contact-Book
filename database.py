import sqlite3
from pathlib import Path
from contextlib import contextmanager


# Store the database in the project directory
DATABASE = Path(__file__).resolve().parent / "contacts.db"


@contextmanager
def get_db_connection():
    """Open a database connection and manage its transaction."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    """Create the contacts table if it does not already exist."""
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT
            )
        """)


def get_all_contacts():
    """Retrieve all contacts, ordered by their IDs."""
    with get_db_connection() as connection:
        rows = connection.execute("""
            SELECT id, first_name, last_name, email, phone
            FROM contacts
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_contact(contact_id):
    """Retrieve one contact using its database ID."""
    with get_db_connection() as connection:
        row = connection.execute("""
            SELECT id, first_name, last_name, email, phone
            FROM contacts
            WHERE id = ?
        """, (contact_id,)).fetchone()

        return dict(row) if row else None


def add_contact(first_name, last_name, email, phone):
    """Insert a new contact and return its ID."""
    with get_db_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO contacts (first_name, last_name, email, phone)
            VALUES (?, ?, ?, ?)
        """, (first_name, last_name, email, phone))

        return cursor.lastrowid


def update_contact(contact_id, first_name, last_name, email, phone):
    """Update an existing contact. Return True if it exists."""
    with get_db_connection() as connection:
        cursor = connection.execute("""
            UPDATE contacts
            SET first_name = ?,
                last_name = ?,
                email = ?,
                phone = ?
            WHERE id = ?
        """, (first_name, last_name, email, phone, contact_id))

        return cursor.rowcount > 0


def delete_contact(contact_id):
    """Delete a contact. Return True if it existed."""
    with get_db_connection() as connection:
        cursor = connection.execute("""
            DELETE FROM contacts
            WHERE id = ?
        """, (contact_id,))

        return cursor.rowcount > 0
