"""
Defines tests for user registration functionality.
"""
from sqlite3 import Connection

import pytest
from flask import Response
from flask.testing import FlaskClient
from werkzeug.security import check_password_hash


def test_registration_page_response(client: FlaskClient):
    """
    Verify that the registration page loads successfully.
    """
    response: Response = client.get('/register')

    assert response.status_code == 200
    assert b"Register - Used Textbook Marketplace" in response.data
    assert b'Username:' in response.data
    assert b'Password:' in response.data


def test_successful_registration_creates_user(
    client: FlaskClient,
    connection: Connection,
):
    """
    Verify that valid registration creates a new user.
    """
    response: Response = client.post(
        '/register',
        data={
            'username': 'newuser',
            'password': 'testpassword',
        }
    )

    user = connection.execute(
        "SELECT username FROM User WHERE username = ?;",
        ('newuser',)
    ).fetchone()

    assert response.status_code == 200
    assert b"You have been successfully registered." in response.data
    assert user is not None
    assert user[0] == 'newuser'


def test_registration_hashes_password(
    client: FlaskClient,
    connection: Connection,
):
    """
    Verify that registration stores a password hash instead of plaintext.
    """
    client.post(
        '/register',
        data={
            'username': 'hashuser',
            'password': 'testpassword',
        }
    )

    user = connection.execute(
        "SELECT password_hash FROM User WHERE username = ?;",
        ('hashuser',)
    ).fetchone()

    assert user is not None
    assert user[0] != 'testpassword'
    assert check_password_hash(user[0], 'testpassword')


def test_registration_rejects_duplicate_username(
    client: FlaskClient,
    connection: Connection,
):
    """
    Verify that registration rejects an existing username.
    """
    client.post(
        '/register',
        data={
            'username': 'duplicate',
            'password': 'password1',
        }
    )

    response: Response = client.post(
        '/register',
        data={
            'username': 'duplicate',
            'password': 'password2',
        }
    )

    users = connection.execute(
        "SELECT * FROM User WHERE username = ?;",
        ('duplicate',)
    ).fetchall()

    assert response.status_code == 200
    assert (
        b"Username already exists. Please choose another username."
        in response.data
    )
    assert len(users) == 1


@pytest.mark.parametrize(
    "username",
    [
        "",
        "abcdefghijk",
    ],
)
def test_registration_rejects_invalid_username_length(
    client: FlaskClient,
    connection: Connection,
    username,
):
    """
    Verify that registration rejects usernames outside 1 to 10 characters.
    """
    response: Response = client.post(
        '/register',
        data={
            'username': username,
            'password': 'testpassword',
        }
    )

    users = connection.execute(
        "SELECT * FROM User;"
    ).fetchall()

    assert response.status_code == 200
    assert (
        b"Username must be between 1 and 10 characters."
        in response.data
    )
    assert len(users) == 0


@pytest.mark.parametrize(
    "username",
    [
        "a",
        "abcdefghij",
    ],
)
def test_registration_accepts_valid_username_boundaries(
    client: FlaskClient,
    connection: Connection,
    username,
):
    """
    Verify that registration accepts usernames of 1 and 10 characters.
    """
    response: Response = client.post(
        '/register',
        data={
            'username': username,
            'password': 'testpassword',
        }
    )

    user = connection.execute(
        "SELECT username FROM User WHERE username = ?;",
        (username,)
    ).fetchone()

    assert response.status_code == 200
    assert b"You have been successfully registered." in response.data
    assert user is not None
    assert user[0] == username


def test_registration_rejects_empty_password(
    client: FlaskClient,
    connection: Connection,
):
    """
    Verify that registration rejects an empty password.
    """
    response: Response = client.post(
        '/register',
        data={
            'username': 'newuser',
            'password': '',
        }
    )

    user = connection.execute(
        "SELECT username FROM User WHERE username = ?;",
        ('newuser',)
    ).fetchone()

    assert response.status_code == 200
    assert b"Password must not be empty." in response.data
    assert user is None


def test_successful_registration_links_to_login(client: FlaskClient):
    """
    Verify that successful registration provides a link to the login page.
    """
    response: Response = client.post(
        '/register',
        data={
            'username': 'newuser',
            'password': 'testpassword',
        }
    )

    assert response.status_code == 200
    assert b'href="/login"' in response.data
    assert b"Back to Login" in response.data
