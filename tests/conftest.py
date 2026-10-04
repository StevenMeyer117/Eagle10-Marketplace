import sqlite3

import pytest

from flaskr import create_app


@pytest.fixture
def app(tmp_path):
    """
    Create a Flask test application using a temporary SQLite database.
    """
    database_path = tmp_path / "test.sqlite"

    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(database_path),
        }
    )

    connection = sqlite3.connect(database_path)

    with app.open_resource("schema.sql") as schema_file:
        connection.executescript(
            schema_file.read().decode("utf8")
        )

    connection.close()

    yield app


@pytest.fixture
def client(app):
    """
    Create a Flask test client using the temporary test application.
    """
    return app.test_client()
