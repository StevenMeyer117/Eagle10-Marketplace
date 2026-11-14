import pytest


def test_add_credits_requires_login(client):
    """
    Verify a logged-out user is redirected to the login page.
    """
    response = client.get('/add-credits')

    assert response.status_code == 302
    assert response.headers['Location'] == '/login'


def test_add_credits_page_accessible_when_logged_in(client):
    """
    Verify a logged-in user can access the Add Credits page.
    """
    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = 1

    response = client.get('/add-credits')

    assert response.status_code == 200
    assert b'Add Credits' in response.data
    assert b'Visa' in response.data
    assert b'Mastercard' in response.data


def test_add_credits_updates_balance(client, cursor):
    """
    Verify a valid credit addition updates and displays the user's balance.
    """
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("credituser", "test-password-hash")
    )
    user_id = cursor.lastrowid
    cursor.connection.commit()

    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = user_id

    response = client.post(
        '/add-credits',
        data={
            'amount': '25.50',
            'payment_method': 'visa'
        }
    )

    assert response.status_code == 200
    assert b'$25.50 successfully added to your account.' in response.data
    assert b'New balance: $125.50' in response.data

    cursor.execute(
        "SELECT credits FROM User WHERE id = ?;",
        (user_id,)
    )
    balance = cursor.fetchone()[0]

    assert balance == 125.50


@pytest.mark.parametrize(
    "amount",
    [
        "",
        "abc",
        "0",
        "-10.00",
        "10.001",
        "nan",
        "inf",
    ]
)
def test_add_credits_rejects_invalid_amounts(client, cursor, amount):
    """
    Verify invalid credit amounts are rejected without changing credits.
    """
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("badamount", "test-password-hash")
    )
    user_id = cursor.lastrowid
    cursor.connection.commit()

    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = user_id

    response = client.post(
        '/add-credits',
        data={
            'amount': amount,
            'payment_method': 'visa'
        }
    )

    assert response.status_code == 200

    cursor.execute(
        "SELECT credits FROM User WHERE id = ?;",
        (user_id,)
    )
    balance = cursor.fetchone()[0]

    assert balance == 100.00


def test_add_credits_rejects_invalid_payment_method(client, cursor):
    """
    Verify an invalid payment method is rejected without changing credits.
    """
    cursor.execute(
        "INSERT INTO User (username, password_hash) VALUES (?, ?);",
        ("badpayment", "test-password-hash")
    )
    user_id = cursor.lastrowid
    cursor.connection.commit()

    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = user_id

    response = client.post(
        '/add-credits',
        data={
            'amount': '25.00',
            'payment_method': 'cash'
        }
    )

    assert response.status_code == 200
    assert b'Please select a valid payment method.' in response.data

    cursor.execute(
        "SELECT credits FROM User WHERE id = ?;",
        (user_id,)
    )
    balance = cursor.fetchone()[0]

    assert balance == 100.00