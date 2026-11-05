from flask.testing import FlaskClient

def login_using_session(client:FlaskClient, user_id=None):
    with client.session_transaction() as session:
        session["is_logged_in"] = True
        session["user_id"] = user_id