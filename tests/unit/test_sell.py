import sqlite3
import pytest

from flaskr.sell import create_listing
from flask import Response
from flask.testing import FlaskClient
from tests.utils import login_using_session


def test_create_listing_with_valid_seller(tmp_path):
    """
    Verify that a textbook listing is created for an existing seller.
    """
    database_path = tmp_path / "test_sell.sqlite"
    connection = sqlite3.connect(database_path)

    connection.execute(
        """
        CREATE TABLE User (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        );
        """
    )

    connection.execute(
        """
        CREATE TABLE Textbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            cost DECIMAL(10,2),
            seller_id INTEGER REFERENCES User(id)
        );
        """
    )

    connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("user1", "test-password-hash")
    )
    connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("user2", "test-password-hash")
    )
    connection.commit()

    result = create_listing(
        connection,
        2,
        "Introduction to Cryptography",
        50.00,
    )

    connection.close()

    verification_connection = sqlite3.connect(database_path)

    textbook = verification_connection.execute(
        """
        SELECT title, cost, seller_id
        FROM Textbook;
        """
    ).fetchone()

    assert result is True
    assert textbook == ("Introduction to Cryptography", 50, 2)

    verification_connection.close()


def test_create_listing_with_invalid_seller():
    """
    Verify that a listing is not created for a nonexistent seller.
    """
    connection = sqlite3.connect(":memory:")

    connection.execute(
        """
        CREATE TABLE User (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        );
        """
    )

    connection.execute(
        """
        CREATE TABLE Textbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            cost DECIMAL(10,2),
            seller_id INTEGER REFERENCES User(id)
        );
        """
    )

    result = create_listing(
        connection,
        999,
        "Introduction to Cryptography",
        50.00,
    )

    textbook = connection.execute(
        """
        SELECT title, cost, seller_id
        FROM Textbook;
        """
    ).fetchone()

    assert result is False
    assert textbook is None

    connection.close()


@pytest.mark.parametrize("cost", [0.00, -100.00])
def test_create_listing_rejects_non_positive_cost(tmp_path, cost):
    """
    Verify that a listing with a non-positive cost is not created.
    """
    database_path = tmp_path / "test_sell_invalid_cost.sqlite"
    connection = sqlite3.connect(database_path)

    connection.execute(
        """
        CREATE TABLE User (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        );
        """
    )

    connection.execute(
        """
        CREATE TABLE Textbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            cost DECIMAL(10,2),
            seller_id INTEGER REFERENCES User(id)
        );
        """
    )

    connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("user1", "test-password-hash")
    )
    connection.commit()

    result = create_listing(
        connection,
        1,
        "Introduction to Cryptography",
        cost,
    )

    textbook = connection.execute(
        """
        SELECT title, cost, seller_id
        FROM Textbook;
        """
    ).fetchone()

    assert result is False
    assert textbook is None

    connection.close()


@pytest.mark.parametrize("cost", ["0.00", "-100.00"])
def test_sell_page_rejects_non_positive_cost(client, cursor, cost):
    """
    Verify the Sell route rejects non-positive textbook costs.
    """
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("selluser", "test-password-hash")
    )
    user_id = cursor.lastrowid
    cursor.connection.commit()

    login_using_session(client, user_id)

    response = client.post(
        "/sell",
        data={
            "title": "Introduction to Cryptography",
            "cost": cost,
        }
    )

    assert response.status_code == 200
    assert b"Cost must be at least $0.01" in response.data

    cursor.execute(
        "SELECT id FROM Textbook WHERE seller_id = ?;",
        (user_id,)
    )
    textbook = cursor.fetchone()

    assert textbook is None


def test_create_listing_accepts_minimum_cost(tmp_path):
    """
    Verify that a textbook can be listed for the minimum cost of $0.01.
    """
    database_path = tmp_path / "test_sell_minimum_cost.sqlite"
    connection = sqlite3.connect(database_path)

    connection.execute(
        """
        CREATE TABLE User (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        );
        """
    )

    connection.execute(
        """
        CREATE TABLE Textbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            cost DECIMAL(10,2),
            seller_id INTEGER REFERENCES User(id)
        );
        """
    )

    connection.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("user1", "test-password-hash")
    )
    connection.commit()

    result = create_listing(
        connection,
        1,
        "Introduction to Cryptography",
        0.01,
    )

    textbook = connection.execute(
        """
        SELECT title, cost, seller_id
        FROM Textbook;
        """
    ).fetchone()

    assert result is True
    assert textbook == ("Introduction to Cryptography", 0.01, 1)

    connection.close()


def test_sell_page_redirects_to_login_page_when_not_logged_in(
        client: FlaskClient):
    """
    Verify the Sell page redirects logged-out users to the login page.
    """
    response: Response = client.get('/sell', follow_redirects=True)

    assert response.request.path == "/login"


def test_sell_page_does_not_redirect_to_login_page_when_logged_in(
        client: FlaskClient):
    """
    Verify logged-in users can access the Sell page.
    """
    login_using_session(client)

    response: Response = client.get('/sell', follow_redirects=True)

    assert response.request.path == "/sell"
