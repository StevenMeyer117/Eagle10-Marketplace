import sqlite3
import pytest
from sqlite3 import Connection, Cursor
from flaskr import create_app
from tests.utils import login_using_session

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
def create_user(cursor: Cursor, connection: Connection):
    """
    Creates a user with a unique username for testing.
    """
    def _create_user(username, credits=None):

        if credits is not None:
            cursor.execute(
                "INSERT INTO User (username, password_hash, credits) VALUES (?, ?, ?)",
                (username, "test-password-hash", credits)
            )
        else:
            cursor.execute(
                "INSERT INTO User (username, password_hash) VALUES (?, ?)",
                (username, "test-password-hash")
            )

        connection.commit()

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

@pytest.fixture
def create_user_and_login(create_user, client, cursor: Cursor):

    def _create_user_and_login(username="user1", credits=None):
        create_user(username, credits)

        cursor.execute("SELECT id FROM User WHERE username = ?", [username])
        user_id = cursor.fetchone()[0]

        login_using_session(client, user_id=user_id)
    
    return _create_user_and_login