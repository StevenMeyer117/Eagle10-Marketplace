"""Logged-in users should not access the login or registration pages."""

import pytest


@pytest.mark.parametrize("path", ["/login", "/register"])
def test_logged_in_user_is_redirected_from_auth_pages(client, path):
    with client.session_transaction() as session:
        session["is_logged_in"] = True

    response = client.get(path, follow_redirects=True)

    assert response.status_code == 200
    assert response.request.path == "/"
    assert b"Cannot login or register when logged in!" in response.data


@pytest.mark.parametrize("path", ["/login", "/register"])
def test_logged_in_user_cannot_post_to_auth_pages(client, path):
    with client.session_transaction() as session:
        session["is_logged_in"] = True

    response = client.post(
        path,
        data={"username": "should-not-be-used", "password": "password"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert response.request.path == "/"
    assert b"Cannot login or register when logged in!" in response.data
