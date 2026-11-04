from flask import session

# tracking login session
def get_is_logged_in() -> bool:
    return session.get("is_logged_in", False)

def set_is_logged_in(is_logged_in:bool):
    session["is_logged_in"] = is_logged_in

def get_user_id():
    return session.get("user_id", None)

def set_user_id(user_id):
    session["user_id"] = user_id