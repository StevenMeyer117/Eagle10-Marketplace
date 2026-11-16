import pytest
from flask.testing import FlaskClient
from flask import Response

@pytest.mark.parametrize("credits", [
    10.00,
    12,
    445.10
])
def test_credits_shall_reflect_users_current_credits(client:FlaskClient, create_user_and_login, credits):
    
    create_user_and_login(credits=credits)
    response : Response = client.get('/')
    assert f'<a href="/add-credits">${credits:.2f}</a>' in response.get_data(as_text=True)

def test_login_link_shown_when_logged_out(client:FlaskClient):
    response : Response = client.get('/')
    assert b'<a href="/login">Login</a>' in response.data

def test_login_link_not_shown_when_logged_in(client:FlaskClient, create_user_and_login):

    create_user_and_login()

    response : Response = client.get('/')
    assert b'<a href="/login">Login</a>' not in response.data

@pytest.mark.parametrize("username", [
    "user1",
    "HelloWorld",
    "test 1",
    "12345"
])
def test_username_reflects_current_users(client:FlaskClient, username, create_user_and_login):
    create_user_and_login(username=username)

    response : Response = client.get('/')
    assert f'<p>{username}</p>' in response.get_data(as_text=True)