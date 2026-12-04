import pytest
from pathlib import Path

import database


@pytest.fixture
def database_path(tmp_path, monkeypatch):
    """Give each test its own temporary database."""

    test_database = Path(tmp_path) / "test_contacts.db"

    monkeypatch.setattr(database, "DATABASE", test_database)

    database.init_db()

    return test_database


@pytest.fixture
def client(database_path):
    """Create a Flask test client."""

    import app

    app.app.config["TESTING"] = True

    return app.app.test_client()
