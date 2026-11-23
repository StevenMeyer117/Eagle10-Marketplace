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

@pytest.mark.parametrize('buyer_id', [None, 1, '2'])
def test_purchase_buttons_are_disabled_only_for_own_listings(
    client, connection, create_user, buyer_id
):
    create_user('seller1')
    create_user('seller2')
    listings = [('First seller textbook', 20, 1), ('Second seller textbook', 25, 2)]
    connection.executemany(
        'INSERT INTO Textbook (title, cost, seller_id) VALUES (?, ?, ?)', listings
    )
    connection.commit()
    if buyer_id is not None:
        login_using_session(client, user_id=buyer_id)

    response = client.get('/purchase')
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    for title, _, seller_id in listings:
        listing = page.split(title, 1)[1].split('<hr>', 1)[0]
        assert 'Buy this book' in listing
        assert (' disabled>' in listing) == (str(buyer_id) == str(seller_id))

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
    cursor:Cursor,
    create_user,
    ):
    """
    The payment page should not show Invalid textbook ID
    or Error in collecting textbook data when a valid
    textbook id is given in the get request
    """

    create_user('seller')
    create_user('buyer')
    cursor.execute(
        """INSERT INTO Textbook (title, cost, seller_id)
        VALUES ('Cryptography Theory & Practice', 90.00, 1);"""
    )
    connection.commit()
    
    login_using_session(client, user_id=2)

    response : Response = client.get('/payment?textbook-id=1')

    assert response.status_code == 200
    assert b'Submit Transaction' in response.data

def test_payment_page_rejects_the_listing_owner(client, connection, create_user):
    create_user('seller')
    connection.execute(
        "INSERT INTO Textbook (title, cost, seller_id) VALUES ('Own textbook', 20, 1)"
    )
    connection.commit()
    login_using_session(client, user_id='1')

    response = client.get('/payment?textbook-id=1')

    assert response.status_code == 403
    assert b'You cannot purchase your own textbook' in response.data
    with client.session_transaction() as session:
        assert 'textbook_id' not in session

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
    cursor:Cursor,
    create_user
    ):
    """
    An valid user should be able to complete a transaction
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    create_user("user1")
    connection.commit()

    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })

    assert response.data != b'Invalid User ID'

def test_successful_transaction_with_invalid_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    create_user
    ):
    """
    A user should not be able to purchase a textbook with a valid user id
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 100

    create_user("user1")
    cursor.execute("""INSERT INTO Textbook (title, cost, seller_id)\
                      VALUES ('Cryptography Theory & Practice', 90.00, 1);""")
    connection.commit()

    login_using_session(client, user_id='1')
    response : Response = client.post('/successful-transaction')

    assert response.data == b"Invalid Purchase"

def test_successful_transaction_with_valid_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    create_user
    ):
    """
    A user should be able to purchase a valid textbook id
    """
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    create_user("user1")
    create_user("user2")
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

def test_self_purchase_leaves_the_listing_for_sale_and_credits_unchanged(
    client, connection, create_user
):
    create_user('seller', credits=100)
    connection.execute(
        "INSERT INTO Textbook (title, cost, seller_id) VALUES ('Own textbook', 20, 1)"
    )
    connection.commit()
    login_using_session(client, user_id=1)
    with client.session_transaction() as session:
        session['textbook_id'] = 1

    response = client.post('/successful-transaction')

    assert response.status_code == 403
    assert b'You cannot purchase your own textbook' in response.data
    assert connection.execute('SELECT COUNT(*) FROM Purchase').fetchone()[0] == 0
    assert connection.execute('SELECT credits FROM User').fetchone()[0] == 100
    assert b'Own textbook' in client.get('/purchase').data.split(b'Sold Out!')[0]

def test_successful_transaction_with_bought_textbook(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    create_user
    ):
    """
    A user should be able to purchase a textbook with a valid user id and textbook id
    """

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    create_user("user1")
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
    cursor:Cursor,
    create_user
    ):

    cursor.execute("SELECT COUNT(*) FROM User;")
    assert cursor.fetchone()[0] == 0

    create_user("user1")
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
    create_user,
    cost,
    seller_id
    ):

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', ?, ?);",
                   [cost, seller_id])
    create_user("user1")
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

    assert ending_credits == round(starting_credits - textbook_cost, 2)

@pytest.mark.parametrize('cost, seller_id', [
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
    create_user,
    cost,
    seller_id
    ):

    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', ?, ?);",
                   [cost, seller_id])
    for i in range(0,10):
        create_user(f"user{i}")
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

    assert ending_credits == round(seller_starting_credits + textbook_cost, 2)

def test_sale_shall_be_rejected_on_insufficient_funds(
    client:FlaskClient,
    connection:Connection,
    cursor:Cursor,
    create_user
    ):
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 110, 2);")
    create_user("user1")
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
    cursor:Cursor,
    create_user
    ):
    with client.session_transaction() as session:
        session["textbook_id"] = 1

    cursor.execute("INSERT INTO Textbook(title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 100.00, 2);")
    create_user("user1")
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
