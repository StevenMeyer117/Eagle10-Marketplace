from sqlite3 import Cursor, Connection
from flask import render_template
from . import db
from .access_session import get_user_id, get_is_logged_in

def render_template_with_banner(template_path, **arguments):
    
    return render_template(
        template_path,
        **arguments,
        is_logged_in = get_is_logged_in(),
        username = get_username(),
        current_balance = get_current_balance()
    )

def get_username():

    user_id = get_user_id()
    
    if user_id is None:
        return ""
    
    connection: Connection = db.get_db()
    cursor: Cursor = connection.cursor()
    
    get_username_query = """
    SELECT username
    FROM User
    WHERE id = ?
    """
    
    try:
        result = cursor.execute(get_username_query, [user_id])
        username = result.fetchone()[0]
    except:
        username = ""
    
    return username

def get_current_balance():
    
    user_id = get_user_id()

    if user_id is None:
        return ""
    
    connection: Connection = db.get_db()
    cursor: Cursor = connection.cursor()
    
    get_credits_query = """
    SELECT credits
    FROM User
    WHERE id = ?
    """

    try:
        result = cursor.execute(get_credits_query, [user_id])
        credits = result.fetchone()[0]
        credits = float(credits)
        credits = f"{credits:.2f}"
    except:
        credits = ""
    
    return credits