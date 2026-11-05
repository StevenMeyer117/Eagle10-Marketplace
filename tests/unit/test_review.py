"""Defines tests for the review page functionality."""

from sqlite3 import Connection, Cursor

import pytest
from flask import Response
from flask.testing import FlaskClient
from tests.utils import login_using_session


def test_review_page_get_response(client: FlaskClient):
    """Show the User ID form before a user is selected."""
    login_using_session(client)
    response: Response = client.get('/review')

    assert response.status_code == 200
    assert b'Purchases for User' not in response.data
    assert b'Listings for User' not in response.data


def test_review_page_post_response(client: FlaskClient):
    """The review page accepts GET requests only."""
    
    login_using_session(client, user_id='1')
    response: Response = client.post('/review')

    assert response.status_code == 405


@pytest.mark.parametrize('user_id, expected_message', [
    ('', 'User ID must be a number.'),
    ('abc', 'User ID must be a number.'),
    ('1.5', 'User ID must be a number.'),
    ('0', 'User ID does not exist.'),
    ('-1', 'User ID does not exist.'),
    ('9999', 'User ID does not exist.'),
])
def test_review_page_with_invalid_user_id(
    client: FlaskClient, user_id, expected_message,
):
    """Invalid or nonexistent users receive the appropriate error message."""
    login_using_session(client, user_id=user_id)
    response: Response = client.get('/review')

    assert response.status_code == 200
    assert expected_message.encode() in response.data
    assert b'Purchases for User' not in response.data
    assert b'Listings for User' not in response.data


def test_review_page_with_no_purchases_or_listings(
    client: FlaskClient, connection: Connection, cursor: Cursor,
):
    """An existing user with no activity sees both empty-state messages."""
    cursor.execute('INSERT INTO User DEFAULT VALUES;')
    user_id = cursor.lastrowid
    connection.commit()

    login_using_session(client, user_id=user_id)
    response: Response = client.get('/review')

    assert response.status_code == 200
    assert f'Purchases for User {user_id}'.encode() in response.data
    assert f'Listings for User {user_id}'.encode() in response.data
    assert b'This user has no purchases.' in response.data
    assert b'This user has no listed items.' in response.data


@pytest.mark.parametrize('purchased, expected_status', [
    (False, b'For Sale'),
    (True, b'Sold'),
])
def test_review_page_shows_own_listings_and_sale_status(
    client: FlaskClient, connection: Connection, cursor: Cursor,
    purchased, expected_status,
):
    """Show only the selected seller's listings and their sale status."""
    cursor.executemany('INSERT INTO User (id) VALUES (?);', [(1,), (2,)])
    cursor.executemany(
        'INSERT INTO Textbook (title, cost, seller_id) VALUES (?, ?, ?);',
        [('Review Listing', 12.00, 1), ('Other Seller Listing', 30.00, 2)],
    )
    if purchased:
        cursor.execute(
            'INSERT INTO Purchase (user_id, textbook_id) VALUES (2, 1);'
        )
    connection.commit()

    login_using_session(client, user_id='1')
    response: Response = client.get('/review')

    assert response.status_code == 200
    assert b'Review Listing' in response.data
    assert b'$12' in response.data
    assert expected_status in response.data
    assert b'Other Seller Listing' not in response.data
    assert b'This user has no listed items.' not in response.data
    assert b'This user has no purchases.' in response.data
    other_status = b'For Sale' if purchased else b'Sold'
    assert other_status not in response.data


@pytest.mark.parametrize('has_listing', [False, True])
def test_review_page_shows_only_selected_users_purchases(
    client: FlaskClient, connection: Connection, cursor: Cursor,
    has_listing,
):
    """Show the user's purchases and optional seller listings."""
    cursor.executemany('INSERT INTO User (id) VALUES (?);', [(1,), (2,), (3,)])
    cursor.executemany(
        'INSERT INTO Textbook (title, cost, seller_id) VALUES (?, ?, ?);',
        [
            ('Purchased Review Book', 25.00, 2),
            ('Other Buyer Book', 30.00, 2),
            ('Unpurchased Book', 40.00, 2),
        ],
    )
    cursor.executemany(
        'INSERT INTO Purchase (user_id, textbook_id) VALUES (?, ?);',
        [(1, 1), (3, 2)],
    )
    if has_listing:
        cursor.execute(
            'INSERT INTO Textbook (title, cost, seller_id) '
            "VALUES ('Own Review Listing', 50.00, 1);"
        )
    connection.commit()

    login_using_session(client, user_id='1')
    response: Response = client.get('/review')

    assert response.status_code == 200
    assert b'Purchased Review Book' in response.data
    assert b'$25' in response.data
    assert b'<td>2</td>' in response.data
    assert b'Other Buyer Book' not in response.data
    assert b'Unpurchased Book' not in response.data
    assert b'This user has no purchases.' not in response.data
    assert (b'Own Review Listing' in response.data) == has_listing
    assert (b'This user has no listed items.' in response.data) != has_listing

def test_review_page_redirects_to_login_page_when_not_logged_in(client:FlaskClient):
    response : Response = client.get('/review', follow_redirects=True)
    assert response.request.path == "/login"

def test_review_page_does_not_redirect_to_login_page_when_logged_in(client:FlaskClient):
    
    login_using_session(client)
    
    response : Response = client.get('/review', follow_redirects=True)
    assert response.request.path == "/review"