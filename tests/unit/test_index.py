from flask.testing import FlaskClient
from flask import Response

def test_index_base_url_response(client:FlaskClient):
    response : Response = client.get('/')
    assert response.status_code == 200

def test_index_response(client:FlaskClient):
    response : Response = client.get('/index')
    assert response.status_code == 200
