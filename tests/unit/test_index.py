"""
Defines tests for the index page functionality.
"""

from flask.testing import FlaskClient
from flask import Response

def test_index_base_url_response(client:FlaskClient):
    """
    Tests if the base url "/" gets OK response
    """
    response : Response = client.get('/')
    assert response.status_code == 200

def test_index_response(client:FlaskClient):
    """
    Tests if the "/index" gets OK response
    """
    response : Response = client.get('/index')
    assert response.status_code == 200

def test_login_message_is_shown_when_logged_in(client:FlaskClient):
    
    # log in
    with client.session_transaction() as session:
        session["is_logged_in"] = True
    
    response : Response = client.get('/index')
    
    assert b"&lt;username&gt; is logged in." in response.data

def test_login_message_is_not_shown_when_not_logged_in(client:FlaskClient):
    
    response : Response = client.get('/index')
    
    assert b"&lt;username&gt; is logged in." not in response.data