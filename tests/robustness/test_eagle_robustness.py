import sqlite3

import pytest
from tests.utils import login_using_session

# ---------------------------------------------------------
# Robustness database setup
# ---------------------------------------------------------

def populate_robustness_database(database_path):
    """
    Populate the test database with known baseline data.
    """
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    # Create one known user.
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("robustuser", "test-password-hash")
    )
    seller_id = cursor.lastrowid

    # Create one known textbook owned by the user.
    cursor.execute(
        """
        INSERT INTO Textbook (title, cost, seller_id)
        VALUES (?, ?, ?);
        """,
        ("Robustness Test Textbook", 50.00, seller_id),
    )

    textbook_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return seller_id, textbook_id


# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------

def textbook_count(database_path):
    """
    Return the number of textbooks currently stored in the test database.
    """
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM Textbook;")
    count = cursor.fetchone()[0]
    connection.close()

    return count


# ---------------------------------------------------------
# Robustness test cases
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "description, user_id, expected_message",
    [
        (
            "/review rejects nonnumeric User ID",
            "abc",
            "User ID must be a number.",
        ),
        (
            "/review handles nonexistent User ID",
            "9999",
            "User ID does not exist.",
        ),
        (
            "/review handles negative User ID",
            "-1",
            "User ID does not exist.",
        ),
    ],
)
def test_robustness_review_request(
    client,
    description,
    user_id,
    expected_message,
):
    """
    Verify that exceptional review requests return the expected validation.
    """
    login_using_session(client, user_id=user_id)
    response = client.get("/review")

    assert response.status_code == 200, description
    assert expected_message.encode() in response.data, description


@pytest.mark.parametrize(
    "description, request_path, expected_message",
    [
        (
            "/payment rejects nonnumeric textbook ID",
            "/payment?textbook-id=abc",
            "Invalid textbook ID",
        ),
        (
            "/payment handles missing textbook ID",
            "/payment",
            "Textbook ID is required",
        ),
    ],
)
def test_robustness_payment_request(
    client,
    description,
    request_path,
    expected_message,
):
    """
    Verify that exceptional payment requests return the expected validation.
    """
    login_using_session(client)
    response = client.get(request_path)

    assert response.status_code == 200, description
    assert expected_message.encode() in response.data, description


def test_payment_handles_nonexistent_textbook(client):
    """
    Verify that payment returns the expected error for a nonexistent textbook.
    """
    login_using_session(client)
    response = client.get("/payment?textbook-id=9999")

    assert response.status_code == 200
    assert b"Error in collecting textbook data" in response.data


@pytest.mark.parametrize(
    "description, user_id, expected_message",
    [
        (
            "/successful-transaction rejects nonnumeric User ID",
            "abc",
            "Invalid User ID",
        ),
        (
            "/successful-transaction handles missing User ID",
            None,
            "User ID is required",
        ),
    ],
)
def test_robustness_successful_transaction(
    app,
    client,
    description,
    user_id,
    expected_message,
):
    """
    Verify that exceptional transaction requests do not cause a server failure.
    """
    database_path = app.config["DATABASE"]
    _, textbook_id = populate_robustness_database(database_path)

    with client.session_transaction() as session:
        session["textbook_id"] = textbook_id

    login_using_session(client, user_id=user_id)

    response = client.post("/successful-transaction")

    assert response.status_code == 200, description
    assert expected_message.encode() in response.data, description


def test_successful_transaction_handles_nonexistent_user(app, client):
    """
    Verify that a transaction returns the expected error for a
    nonexistent user.
    """
    database_path = app.config["DATABASE"]
    _, textbook_id = populate_robustness_database(database_path)

    with client.session_transaction() as session:
        session["textbook_id"] = textbook_id

    login_using_session(client, user_id='9999')
    response = client.post("/successful-transaction")

    assert response.status_code == 200
    assert b"Invalid User ID" in response.data


@pytest.mark.parametrize(
    "description, seller_id, title, cost, expected_message",
    [
        (
            "/sell rejects nonnumeric cost without inserting textbook",
            "valid",
            "Invalid Cost Book",
            "abc",
            "Invalid cost",
        ),
        (
            "/sell rejects NaN cost without inserting textbook",
            "valid",
            "NaN Cost Book",
            "NaN",
            "Invalid cost",
        ),
        (
            "/sell rejects positive infinity cost without inserting textbook",
            "valid",
            "Infinity Cost Book",
            "inf",
            "Invalid cost",
        ),
        (
            "/sell rejects negative infinity cost without inserting textbook",
            "valid",
            "Negative Infinity Cost Book",
            "-inf",
            "Invalid cost",
        ),
        (
            "/sell rejects missing title without inserting textbook",
            "valid",
            None,
            "25.00",
            "Title is required",
        ),
        (
            "/sell rejects empty title without inserting textbook",
            "valid",
            "",
            "25.00",
            "Title is required",
        ),
        (
            "/sell rejects whitespace-only title without inserting textbook",
            "valid",
            "   ",
            "25.00",
            "Title is required",
        ),
    ],
)
def test_robustness_sell_request(
    app,
    client,
    description,
    seller_id,
    title,
    cost,
    expected_message,
):
    """
    Verify that invalid sell requests do not insert a textbook.
    """
    database_path = app.config["DATABASE"]
    valid_seller_id, _ = populate_robustness_database(database_path)

    if seller_id == "valid":
        seller_id = str(valid_seller_id)

    data = {
        "cost": cost,
    }

    if title is not None:
        data["title"] = title

    before_count = textbook_count(database_path)

    login_using_session(client, user_id=seller_id)
    response = client.post(
        "/sell",
        data=data,
    )

    after_count = textbook_count(database_path)

    assert response.status_code == 200, description
    assert expected_message.encode() in response.data, description
    assert after_count == before_count, description


def test_sell_handles_nonexistent_seller(app, client):
    """
    Verify that sell rejects a nonexistent seller without inserting a textbook.
    """
    database_path = app.config["DATABASE"]
    populate_robustness_database(database_path)

    before_count = textbook_count(database_path)

    login_using_session(client, user_id='9999')
    response = client.post(
        "/sell",
        data={
            "title": "Invalid Seller Book",
            "cost": "25.00"
        },
    )

    after_count = textbook_count(database_path)

    assert response.status_code == 200
    assert b"Invalid User ID" in response.data
    assert after_count == before_count
