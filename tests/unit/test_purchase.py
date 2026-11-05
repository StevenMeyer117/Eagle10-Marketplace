"""
Defines tests for the purchase related functionality.
"""
from sqlite3 import Connection, Cursor
import pytest
from flask.testing import FlaskClient
from flask import Response
from tests.utils import login_using_session

@pytest.mark.parametrize('url, expected', [
    ['/purchase', 200],
    ['/payment', 200],
    ['/successful-transaction', 405]
])
def test_purchase_pages_get_responses(client:FlaskClient, url, expected):
    """
    The URLs relating to the purchase functionality should get an expected response
    """
    response : Response = client.get(url, follow_redirects=True)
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
    login_using_session(client)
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
    
    login_using_session(client)

    response : Response = client.get('/payment?textbook-id=1')

    assert response.data != b"Textbook ID is required"
    assert response.data != b"Error in collecting textbook data"

@pytest.mark.parametrize('textbook_id', ['', '1', '50', 'test'])
def test_payment_page_with_invalid_textbook_id(client:FlaskClient, textbook_id):
    """
    The payment page should show Invalid textbook ID
    when an invalid textbook id is given in the get request
    """
    login_using_session(client)
    response : Response = client.get(f'/payment?textbook-id={textbook_id}')

    is_invalid_textbook_id = response.data == b"Invalid textbook ID"
    is_error_collected = response.data == b"Error in collecting textbook data"
    assert is_invalid_textbook_id or is_error_collected

@pytest.mark.parametrize('user_id', ['1', '500', 1, 45, 'Hello', 37.5, True])
def test_successful_transaction_page_handles_invalid_user_id(client:FlaskClient, user_id):
    """
    An invalid user should be shown an error page when trying to complete a transaction
    """
    login_using_session(client, user_id=user_id)
    response : Response = client.post('/successful-transaction')

    assert response.data == b'Invalid User ID'

def test_successful_transaction_page_handles_missing_user_id(
    client: FlaskClient
):
    """
    A missing user ID should return a required field message.
    """
    login_using_session(client)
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

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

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

    login_using_session(client, user_id=2)
    response : Response = client.post('/successful-transaction')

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

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

    assert response.data == b"Invalid Purchase"

def test_user_shall_start_with_100_credits(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):

    cursor.execute("SELECT COUNT(*) FROM User;")
    assert cursor.fetchone()[0] == 0

    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    cursor.execute("SELECT credits FROM User;")
    assert cursor.fetchone()[0] == 100.00

def test_credit_shall_be_represented_in_decimal_form(
    client:FlaskClient,
    cursor:Cursor
    ):
    
    cursor.execute("PRAGMA table_info(User);")
    has_credits = False
    for row in cursor.fetchall():
        if row[1] == "credits":
            has_credits = True
            assert row[2] == 'DECIMAL(10,2)'
    
    assert has_credits == True

@pytest.mark.parametrize('cost, seller_id', [
    [90, 1],
    [90, 2],
    [30, 5],
    [0.5, 2],
    [36.99, 2],
    [29.88, 2],
    [0.00000000000000000000000000000001, 4]
])
def test_credits_shall_be_removed_from_buyer_on_successful_sale(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    cost,
    seller_id
    ):

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', ?, ?);",
                   [cost, seller_id])
    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    cursor.execute("SELECT User.credits, Textbook.cost FROM User, Textbook;")
    credits_cost_row = cursor.fetchone()
    starting_credits = credits_cost_row[0]
    textbook_cost = credits_cost_row[1]

    assert textbook_cost <= starting_credits, "Insufficient funds"

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

    assert response.status_code == 200

    cursor.execute("SELECT credits FROM User;")
    ending_credits = cursor.fetchone()[0]

    if seller_id == 1:
        # A user buys a book from himself
        assert ending_credits == starting_credits
    else:
        assert ending_credits == round(starting_credits - textbook_cost, 2)

@pytest.mark.parametrize('cost, seller_id', [
    [90, 1],
    [90, 2],
    [30, 5],
    [0.5, 2],
    [36.99, 2],
    [29.88, 2],
    [0.00000000000000000000000000000001, 4]
])
def test_credits_shall_be_added_to_seller_on_successful_sale(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    cost,
    seller_id
    ):

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', ?, ?);",
                   [cost, seller_id])
    for i in range(0,10):
        cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    cursor.execute("SELECT User.credits, Textbook.cost FROM User, Textbook WHERE User.id = ? AND Textbook.id = ?;",
                   [seller_id, 1])
    credits_cost_row = cursor.fetchone()
    seller_starting_credits = credits_cost_row[0]
    textbook_cost = credits_cost_row[1]

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

    assert response.status_code == 200

    cursor.execute("SELECT credits FROM User WHERE User.id = ?;", [seller_id])
    ending_credits = cursor.fetchone()[0]

    buyer_id = 1
    if buyer_id == seller_id:
        # A user buys a book from himself
        assert ending_credits == seller_starting_credits
    else:
        assert ending_credits == round(seller_starting_credits + textbook_cost, 2)

def test_sale_shall_be_rejected_on_insufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 110, 2);")
    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    cursor.execute("SELECT User.credits, Textbook.cost FROM User, Textbook;")
    credits_cost_row = cursor.fetchone()
    starting_credits = credits_cost_row[0]
    textbook_cost = credits_cost_row[1]

    assert textbook_cost > starting_credits, "Sufficient funds"

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

    assert response.data == b"You do not have enough credits to purchase this textbook"

def test_sale_shall_be_accepted_on_sufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor
    ):
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 100.00, 2);")
    cursor.execute("INSERT INTO User(id) VALUES (NULL);")
    connection.commit()

    cursor.execute("SELECT User.credits, Textbook.cost FROM User, Textbook;")
    credits_cost_row = cursor.fetchone()
    starting_credits = credits_cost_row[0]
    textbook_cost = credits_cost_row[1]

    assert textbook_cost <= starting_credits, "Sufficient funds"

    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })

    assert response.data != b"You do not have enough credits to purchase this textbook"
    assert response.data != b'Invalid User ID'

def test_payment_page_redirects_to_login_page_when_not_logged_in(client:FlaskClient):
    response : Response = client.get('/payment', follow_redirects=True)
    assert response.request.path == "/login"

def test_payment_page_does_not_redirect_to_login_page_when_logged_in(client:FlaskClient):
    
    login_using_session(client)
    
    response : Response = client.get('/payment', follow_redirects=True)
    assert response.request.path == "/payment"