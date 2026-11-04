import sqlite3

from flaskr.sell import create_listing
from flask import Response
from flask.testing import FlaskClient

def test_create_listing_with_valid_seller(tmp_path):
    """
    Verify that a textbook listing is created for an existing seller.
    """
    database_path = tmp_path / "test_sell.sqlite"
    connection = sqlite3.connect(database_path)

    connection.execute(
        """
        CREATE TABLE User (
            id INTEGER PRIMARY KEY AUTOINCREMENT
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

    connection.execute("INSERT INTO User DEFAULT VALUES;")
    connection.execute("INSERT INTO User DEFAULT VALUES;")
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
            id INTEGER PRIMARY KEY AUTOINCREMENT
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

def test_sell_page_redirects_to_login_page_when_not_logged_in(client:FlaskClient):
    response : Response = client.get('/sell', follow_redirects=True)
    assert response.request.path == "/login"

def test_sell_page_does_not_redirect_to_login_page_when_logged_in(client:FlaskClient):
    
    with client.session_transaction() as session:
        session["is_logged_in"] = True
    
    response : Response = client.get('/sell', follow_redirects=True)
    assert response.request.path == "/sell"