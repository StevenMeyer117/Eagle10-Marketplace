import pytest
from flask.testing import FlaskClient
from flask import Response, session
from sqlite3 import Connection, Cursor

@pytest.mark.parametrize('URL, expected', [
    ['/purchase', 200],
    ['/payment', 200],
    ['/successful-transaction', 405]
])
def test_purchase_pages_get_responses(client:FlaskClient, URL, expected):
    response : Response = client.get(URL)
    assert response.status_code == expected

def test_successful_transaction_page_post(client:FlaskClient):
    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })
    assert response.status_code == 200

def test_payment_page_with_no_textbook_id(client:FlaskClient):
    
    response : Response = client.get('/payment')
    
    assert response.data == b"Invalid textbook ID"

def test_payment_page_with_valid_textbook_id(client:FlaskClient, connection:Connection, cursor:Cursor):
    
    cursor.execute(
        "INSERT INTO Textbook (title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 90.00, 1);"
    )
    connection.commit()
    
    response : Response = client.get('/payment?textbook-id=1')
    
    assert response.data != b"Textbook ID is required"
    assert response.data != b"Error in collecting textbook data"

@pytest.mark.parametrize('textbook_id', ['', '1', '50', 'test'])
def test_payment_page_with_invalid_textbook_id(client:FlaskClient, textbook_id):
    
    response : Response = client.get(f'/payment?textbook-id={textbook_id}')
    
    assert response.data == b"Invalid textbook ID" or response.data == b"Error in collecting textbook data"

@pytest.mark.parametrize('user_id', ['1','500', 1, 45, 'Hello', None, 37.5, True])
def test_successful_transaction_page_handles_invalid_user_id(client:FlaskClient, user_id):
    response : Response = client.post('/successful-transaction', data={
        'user-id': user_id
    })
    
    assert response.data == b'Invalid User ID'

def test_successful_transaction_page_handles_valid_user_id(client:FlaskClient, connection:Connection, cursor:Cursor):
    with client.session_transaction() as session:
        session["textbook_id"] = 1
    
    cursor.execute("INSERT INTO User VALUES (NULL);")
    connection.commit()
    
    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })
    
    assert response.data != b'Invalid User ID'

def test_successful_transaction_with_invalid_textbook(client:FlaskClient, connection:Connection, cursor:Cursor):
    with client.session_transaction() as session:
        session["textbook_id"] = 100
    
    cursor.execute("INSERT INTO User VALUES (NULL);")
    cursor.execute("INSERT INTO Textbook (title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 90.00, 1);")
    connection.commit()
    
    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })
    
    assert response.data == b"Invalid Purchase"

def test_successful_transaction_with_valid_textbook(client:FlaskClient, connection:Connection, cursor:Cursor):
    with client.session_transaction() as session:
        session["textbook_id"] = 1
    
    cursor.execute("INSERT INTO User VALUES (NULL);")
    cursor.execute("INSERT INTO User VALUES (NULL);")
    cursor.execute("INSERT INTO Textbook (title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 90.00, 1);")
    connection.commit()
    
    response : Response = client.post('/successful-transaction', data={
        'user-id': '2'
    })
    
    assert response.data != b"Invalid Purchase"
    
    cursor.execute("SELECT * FROM Purchase")
    purchase = cursor.fetchone()
    
    # confirm user 2 has bought textbook 1
    assert purchase[0] == 2 and purchase[1] == 1

def test_successful_transaction_with_bought_textbook(client:FlaskClient, connection:Connection, cursor:Cursor):
    with client.session_transaction() as session:
        session["textbook_id"] = 1
    
    cursor.execute("INSERT INTO User VALUES (NULL);")
    cursor.execute("INSERT INTO Textbook (title, cost, seller_id) VALUES ('Cryptography Theory & Practice', 90.00, 1);")
    cursor.execute("INSERT INTO Purchase (user_id, textbook_id) VALUES (1,1);")
    connection.commit()
    
    response : Response = client.post('/successful-transaction', data={
        'user-id': '1'
    })
    
    assert response.data == b"Invalid Purchase"