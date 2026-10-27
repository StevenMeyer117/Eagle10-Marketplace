"""
Defines tests for the purchase related functionality.
"""
from sqlite3 import Connection, Cursor
import pytest
from flask.testing import FlaskClient
from flask import Response

@pytest.mark.parametrize('url, expected', [
    ['/purchase', 200],
    ['/payment', 200],
    ['/successful-transaction', 405]
])
def test_purchase_pages_get_responses(client:FlaskClient, url, expected):
    """
    The URLs relating to the purchase functionality should get an expected response
    """
    response : Response = client.get(url)
    assert response.status_code == expected

def test_successful_transaction_page_post(client:FlaskClient):
    """
    The successful transaction page should get an OK response when posting with valid data
    """
    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })
    assert response.status_code == 200

def test_payment_page_with_no_textbook_id(client:FlaskClient):
    """
    The payment page should show Invalid textbook ID when no textbook id is given in the get request
    """
    response : Response = client.get('/payment')
    assert response.data == b"Textbook ID is required"

def test_payment_page_with_valid_textbook_id(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    """
    The payment page should not show Invalid textbook ID
    or Error in collecting textbook data when a valid
    textbook id is given in the get request
    """

    cursor.execute(
        """INSERT INTO Textbook (title, cost, seller_id)
        VALUES ('Cryptography Theory & Practice', 90.00, 1);"""
    )
    connection.commit()

    response : Response = client.get('/payment?textbook-id=1')

    assert response.data != b"Textbook ID is required"
    assert response.data != b"Error in collecting textbook data"

@pytest.mark.parametrize('textbook_id', ['', '1', '50', 'test'])
def test_payment_page_with_invalid_textbook_id(client:FlaskClient, textbook_id):
    """
    The payment page should show Invalid textbook ID
    when an invalid textbook id is given in the get request
    """
    response : Response = client.get(f'/payment?textbook-id={textbook_id}')

    is_invalid_textbook_id = response.data == b"Invalid textbook ID"
    is_error_collected = response.data == b"Error in collecting textbook data"
    assert is_invalid_textbook_id or is_error_collected

@pytest.mark.parametrize('user_id', ['1', '500', 1, 45, 'Hello', 37.5, True])
def test_successful_transaction_page_handles_invalid_user_id(client:FlaskClient, user_id):
    """
    An invalid user should be shown an error page when trying to complete a transaction
    """
    response : Response = client.post('/successful-transaction', data={
        'user-id': user_id
    })

    assert response.data == b'Invalid User ID'

def test_successful_transaction_page_handles_missing_user_id(
    client: FlaskClient
):
    """
    A missing user ID should return a required field message.
    """
    response: Response = client.post('/successful-transaction', data={})

    assert response.data == b'User ID is required'


def test_successful_transaction_page_handles_valid_user_id(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    """
    An valid user should be able to complete a transaction
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })

    assert response.data != b'Invalid User ID'

def test_successful_transaction_with_invalid_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    """
    A user should not be able to purchase a textbook with a valid user id
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 100

    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    cursor.execute("""INSERT INTO Textbook (title, cost, seller_id)\
                      VALUES ('Cryptography Theory & Practice', 90.00, 1);""")
    connection.commit()

    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })

    assert response.data == b"Invalid Purchase"

def test_successful_transaction_with_valid_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    """
    A user should be able to purchase a valid textbook id
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    cursor.execute("""INSERT INTO Textbook (title, cost, seller_id)
                    VALUES ('Cryptography Theory & Practice', 90.00, 1);""")
    connection.commit()

    response : Response = client.post('/successful-transaction', data={
        'user-id': '2'
    })

    assert response.data != b"Invalid Purchase"

    cursor.execute("SELECT * FROM Purchase")
    purchase = cursor.fetchone()

    # confirm user 2 has bought textbook 1
    assert purchase[0] == 2 and purchase[1] == 1

def test_successful_transaction_with_bought_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    """
    A user should be able to purchase a textbook with a valid user id and textbook id
    """

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    cursor.execute("""INSERT INTO Textbook (title, cost, seller_id)
                      VALUES ('Cryptography Theory & Practice', 90.00, 1);""")
    cursor.execute("INSERT INTO Purchase (user_id, textbook_id) VALUES (1,1);")
    connection.commit()

    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })

    assert response.data == b"Invalid Purchase"

def test_credit_shall_be_represented_in_decimal_form(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_users_shall_have_credits_associated_with_their_accounts(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_credits_shall_be_removed_from_buyer_on_successful_sale(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_credits_shall_be_added_to_seller_on_successful_sale(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_sale_shall_be_rejected_on_insufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_sale_shall_be_accepted_on_sufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_user_shall_buy_multiple_books_with_sufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_user_shall_fail_to_buy_multiple_books_with_insufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass

def test_user_shall_buy_book_after_recieving_sufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    pass