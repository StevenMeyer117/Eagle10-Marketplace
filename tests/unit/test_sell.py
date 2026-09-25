import sqlite3

from flaskr.sell import create_listing


def test_create_listing_with_valid_seller():
    """
    Verify that a textbook listing is created for an existing seller.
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

    connection.execute("INSERT INTO User DEFAULT VALUES;")
    connection.commit()

    result = create_listing(
        connection,
        1,
        "Introduction to Cryptography",
        50.00,
    )

    textbook = connection.execute(
        """
        SELECT title, cost, seller_id
        FROM Textbook;
        """
    ).fetchone()

    assert result is True
    assert textbook == ("Introduction to Cryptography", 50, 1)

    connection.close()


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
