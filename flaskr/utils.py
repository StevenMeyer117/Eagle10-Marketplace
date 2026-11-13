"""
Utility functions with shared functionality
for the flask system.
"""

from sqlite3 import Cursor, Connection
from flask import render_template
from . import db
from .access_session import get_user_id, get_is_logged_in

def render_template_with_banner(template_path, **arguments):
    """
    Renders html template with banner
    and other any other named arguments
    """

    return render_template(
        template_path,
        **arguments,
        is_logged_in = get_is_logged_in(),
        username = get_username(),
        current_balance = get_current_balance()
    )

def get_username():
    """
    Returns username of the current
    user (user_id) logged in. Returns ""
    if user_id is invalid.
    """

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
    except TypeError:
        username = ""

    return username

def get_current_balance():
    """
    Returns credits of the current
    user (user_id) logged in. Returns ""
    if user_id is invalid.
    """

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
        current_balance = result.fetchone()[0]
        current_balance = float(current_balance)
        current_balance = f"{current_balance:.2f}"
    except ValueError:
        current_balance = ""
    except TypeError:
        current_balance = ""

    return current_balance
