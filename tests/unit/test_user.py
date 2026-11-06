import sqlite3

import pytest

from sqlite3 import Cursor


def test_user_has_username_and_password_hash(cursor: Cursor):
    """
    Verify that users have username and password hash fields.
    """
    cursor.execute("PRAGMA table_info(User);")
    columns = [row[1] for row in cursor.fetchall()]

    assert "username" in columns
    assert "password_hash" in columns


def test_user_requires_username(cursor: Cursor):
    """
    Verify that a user cannot be created without a username.
    """
    with pytest.raises(sqlite3.IntegrityError):
        cursor.execute(
            "INSERT INTO User (password_hash) VALUES (?);",
            ("test-password-hash",)
        )


def test_username_must_be_unique(cursor: Cursor):
    """
    Verify that two users cannot have the same username.
    """
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("user1", "test-password-hash")
    )

    with pytest.raises(sqlite3.IntegrityError):
        cursor.execute(
            "INSERT INTO User (username, password_hash) VALUES (?, ?);",
            ("user1", "another-test-password-hash")
        )


@pytest.mark.parametrize(
    "username, should_succeed",
    [
        ("", False),
        ("a", True),
        ("abcdefghij", True),
        ("abcdefghijk", False),
    ],
)
def test_username_length_boundaries(
    cursor: Cursor,
    username,
    should_succeed,
):
    """
    Verify that usernames must be between 1 and 10 characters.
    """
    if should_succeed:
        cursor.execute(
            "INSERT INTO User (username, password_hash) VALUES (?, ?);",
            (username, "test-password-hash")
        )
    else:
        with pytest.raises(sqlite3.IntegrityError):
            cursor.execute(
                "INSERT INTO User (username, password_hash) VALUES (?, ?);",
                (username, "test-password-hash")
            )


def test_user_requires_password_hash(cursor: Cursor):
    """
    Verify that a user cannot be created without a password hash.
    """
    with pytest.raises(sqlite3.IntegrityError):
        cursor.execute(
            "INSERT INTO User (username) VALUES (?);",
            ("user1",)
        )
