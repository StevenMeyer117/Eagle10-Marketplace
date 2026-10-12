""" Handles initialization of database and subsequent connecting operations. """

import sqlite3
from datetime import datetime
import click
from flask import current_app, g

def get_db():
    """ Connects to database. """
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row

    return g.db

def close_db(e=None):
    """ Closes connection to database. """
    if e is None:
        pass

    db = g.pop('db', None)

    if db is not None:
        db.close()

def init_db():
    """ Initializes database with mock data. """
    db = get_db()

    with current_app.open_resource('schema.sql') as f:
        db.executescript(f.read().decode('utf8'))

    ### INSERT FAKE DATA -- REMOVE
    with current_app.open_resource('insert_fake_data.sql') as f:
        db.executescript(f.read().decode('utf8'))

@click.command('init-db')
def init_db_command():
    """Clear the existing data and create new tables."""
    init_db()
    click.echo('Initialized the database.')

sqlite3.register_converter(
    "timestamp", lambda v: datetime.fromisoformat(v.decode())
)

def init_app(app):
    """ Initialize app. """
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
