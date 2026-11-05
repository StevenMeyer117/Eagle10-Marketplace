"""
A set of functions designed to help
access the session variables in a
standardized way.
"""
from flask import session

# tracking login session
def get_is_logged_in() -> bool:
    """
    Returns the variable 'is_logged_in' from the flask session
    """
    return session.get("is_logged_in", False)

def set_is_logged_in(is_logged_in:bool):
    """
    Sets the variable 'is_logged_in' in the flask session
    """
    session["is_logged_in"] = is_logged_in

def get_user_id():
    """
    Returns the variable 'user_id' from the flask session.
    user_id is None if not logged in.
    """
    return session.get("user_id", None)

def set_user_id(user_id):
    """
    sets the variable 'user_id' in the flask session
    """
    session["user_id"] = user_id
