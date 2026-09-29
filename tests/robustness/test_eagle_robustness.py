import sqlite3

import pytest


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
    cursor.execute("INSERT INTO User DEFAULT VALUES;")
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
    "description, request_path",
    [
        (
            "/review rejects nonnumeric User ID",
            "/review?user-id=abc",
        ),
        (
            "/review handles nonexistent User ID",
            "/review?user-id=9999",
        ),
        (
            "/review handles negative User ID",
            "/review?user-id=-1",
        ),
        (
            "/payment rejects nonnumeric textbook ID",
            "/payment?textbook-id=abc",
        ),
        (
            "/payment handles missing textbook ID",
            "/payment",
        ),
        (
            "/payment handles nonexistent textbook ID",
            "/payment?textbook-id=9999",
        ),
    ],
)
def test_robustness_get_request(client, description, request_path):
    """
    Verify that exceptional GET requests do not cause a server failure.
    """
    response = client.get(request_path)

    assert response.status_code < 500, description


@pytest.mark.parametrize(
    "description, user_id",
    [
        (
            "/successful-transaction rejects nonnumeric User ID",
            "abc",
        ),
        (
            "/successful-transaction handles missing User ID",
            None,
        ),
        (
            "/successful-transaction handles nonexistent User ID",
            "9999",
        ),
    ],
)
def test_robustness_successful_transaction(
    app,
    client,
    description,
    user_id,
):
    """
    Verify that exceptional transaction requests do not cause a server failure.
    """
    database_path = app.config["DATABASE"]
    _, textbook_id = populate_robustness_database(database_path)

    data = {
        "textbook-id": str(textbook_id),
    }

    if user_id is not None:
        data["user-id"] = user_id

    response = client.post(
        "/successful-transaction",
        data=data,
    )

    assert response.status_code < 500, description


@pytest.mark.parametrize(
    "description, seller_id, title, cost",
    [
        (
            "/sell rejects nonexistent seller without inserting textbook",
            "9999",
            "Invalid Seller Book",
            "25.00",
        ),
        (
            "/sell rejects nonnumeric cost without inserting textbook",
            "valid",
            "Invalid Cost Book",
            "abc",
        ),
        (
            "/sell rejects missing title without inserting textbook",
            "valid",
            None,
            "25.00",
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
):
    """
    Verify that invalid sell requests do not insert a textbook.
    """
    database_path = app.config["DATABASE"]
    valid_seller_id, _ = populate_robustness_database(database_path)

    if seller_id == "valid":
        seller_id = str(valid_seller_id)

    data = {
        "seller-id": seller_id,
        "cost": cost,
    }

    if title is not None:
        data["title"] = title

    before_count = textbook_count(database_path)

    response = client.post(
        "/sell",
        data=data,
    )

    after_count = textbook_count(database_path)

    assert response.status_code < 500, description
    assert after_count == before_count, description
