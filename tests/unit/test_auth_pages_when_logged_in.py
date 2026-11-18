"""Logged-in users should not access the login or registration pages."""

import pytest


@pytest.mark.parametrize("path", ["/login", "/register"])
def test_logged_in_user_is_redirected_from_auth_pages(client, path):
    """
    Visiting either the login or registration page sends them back to the
    home page and shows 'Cannot login or register when logged in!'
    """

    with client.session_transaction() as session:
        session["is_logged_in"] = True

    response = client.get(path, follow_redirects=True)

    assert response.status_code == 200
    assert response.request.path == "/"
    assert b"Cannot login or register when logged in!" in response.data


@pytest.mark.parametrize("path", ["/login", "/register"])
def test_logged_in_user_cannot_post_to_auth_pages(client, path):
    """
    Submitting either page’s form does the same, so a POST can’t bypass
    the redirect.
    """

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
