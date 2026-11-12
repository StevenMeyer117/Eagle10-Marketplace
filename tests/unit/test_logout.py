def test_logout_clears_session(client):
    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = 1

    response = client.get('/logout')

    assert response.status_code == 302
    assert response.headers['Location'] == '/'

    with client.session_transaction() as session:
        assert session['is_logged_in'] is False
        assert session['user_id'] is None


def test_logout_blocks_protected_route(client):
    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = 1

    client.get('/logout')

    response = client.get('/review')

    assert response.status_code == 302
    assert response.headers['Location'] == '/login'


def test_logout_message_displayed_once(client):
    with client.session_transaction() as session:
        session['is_logged_in'] = True
        session['user_id'] = 1

    response = client.get('/logout', follow_redirects=True)

    assert response.status_code == 200
    assert b'Logged out.' in response.data

    response = client.get('/')

    assert b'Logged out.' not in response.data
