"""Tests for user login functionality."""
from sqlite3 import Connection

from flask import Response
from flask.testing import FlaskClient
from werkzeug.security import generate_password_hash


def test_login_page_response(client: FlaskClient):
    """The login form is available on GET."""
    response: Response = client.get('/login')

    assert response.status_code == 200
    assert b'Username:' in response.data
    assert b'Password:' in response.data
    assert b'<input type="password" id="password" name="password" required>' in response.data
    assert b'<button type="button" id="password-visibility"' in response.data
    assert b'>Show password</button>' in response.data


def test_successful_login_sets_session_and_redirects(
    client: FlaskClient, connection: Connection,
):
    """Correct credentials log in the username and redirect home."""
    cursor = connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ('loginuser', generate_password_hash('testpassword')),
    )

    user_id = cursor.lastrowid

    connection.commit()
    response = client.post('/login', data={
        'username': 'loginuser', 'password': 'testpassword',
    })

    assert response.status_code == 302
    assert response.location.endswith('/')
    with client.session_transaction() as session:
        assert session['is_logged_in'] is True
        assert session['user_id'] == user_id


def test_login_rejects_unknown_username(client: FlaskClient):
    """An unknown username receives the invalid credentials message."""
    response = client.post('/login', data={
        'username': 'missing', 'password': 'testpassword',
    })

    assert response.status_code == 200
    assert b'Invalid username or password.' in response.data


def test_login_rejects_incorrect_password(
    client: FlaskClient, connection: Connection,
):
    """A wrong password does not establish a login session."""
    connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ('loginuser', generate_password_hash('correctpassword')),
    )
    connection.commit()
    response = client.post('/login', data={
        'username': 'loginuser', 'password': 'wrongpassword',
    })

    assert response.status_code == 200
    assert b'Invalid username or password.' in response.data
    with client.session_transaction() as session:
        assert session.get('is_logged_in', False) is False
        assert session.get('user_id') is None
