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
