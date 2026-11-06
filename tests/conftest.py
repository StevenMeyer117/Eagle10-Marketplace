import sqlite3
import pytest
from sqlite3 import Connection, Cursor
from flaskr import create_app

@pytest.fixture
def connection(app):
    """
    Yields the database connection for test.sqlite
    """
    database_path = app.config["DATABASE"]
    connection : Connection = sqlite3.connect(database_path)
    yield connection
    connection.close()

@pytest.fixture
def cursor(connection:Connection):
    """
    Yields the cursor for the connection for test.sqlite
    """
    cursor : Cursor = connection.cursor()
    yield cursor
    connection.rollback()
    cursor.close()

@pytest.fixture
def create_user(cursor: Cursor):
    """
    Creates a user with a unique username for testing.
    """
    def _create_user(username):
        cursor.execute(
            "INSERT INTO User (username, password_hash) VALUES (?, ?)",
            (username, "test-password-hash")
        )

    return _create_user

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
