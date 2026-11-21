""" Initialize the site via Flaskr. """

import os
import math

from sqlite3 import Connection, Cursor, IntegrityError
from flask import Flask, render_template, redirect, request, session, flash
from werkzeug.security import check_password_hash, generate_password_hash

from .sell import create_listing
from . import db
from .access_session import get_is_logged_in, get_user_id, set_user_id, set_is_logged_in
from .utils import render_template_with_banner

def create_app(test_config=None):
    """ Create and configure the app """

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'flaskr.sqlite'),
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if get_is_logged_in() is True:
            flash("Cannot login or register when logged in!", "alert")
            return redirect('/')

        # Show the form unless credentials were submitted.
        if request.method == 'GET':
            return render_template_with_banner("login.html")

        # retrieve input username and password
        username, password = request.form.get('username', ''), request.form.get('password', '')

        # Find the account, then verify its stored password hash.
        cursor: Cursor = db.get_db().cursor()

        # get user_id and password hash for corresponding username if exists
        cursor.execute("SELECT id, password_hash FROM User WHERE username = ?;",(username,))

        user = cursor.fetchone()

        # check if valid
        if user is None or not check_password_hash(user['password_hash'], password):
            return render_template_with_banner("login.html", error="Invalid username or password.")

        # sign in the user
        set_is_logged_in(True)
        set_user_id(user['id'])

        return redirect('/')

    @app.route('/logout')
    def logout():
        """
        Log out the current user and clear their session information.
        """
        set_is_logged_in(False)
        set_user_id(None)
        flash("Logged out.")

        return redirect('/')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if get_is_logged_in() is True:
            flash("Cannot login or register when logged in!", "alert")
            return redirect('/')

        connection: Connection = db.get_db()
        cursor: Cursor = connection.cursor()

        if request.method == 'GET':
            return render_template_with_banner("register.html")

        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if len(username) < 1 or len(username) > 10:
            return render_template_with_banner(
                "register.html",
                error="Username must be between 1 and 10 characters."
            )

        if not password:
            return render_template_with_banner(
                "register.html",
                error="Password must not be empty."
            )

        password_hash = generate_password_hash(password)

        try:
            cursor.execute(
                "INSERT INTO User (username, password_hash) VALUES (?, ?);",
                (username, password_hash)
            )
            connection.commit()
        except IntegrityError:
            return render_template_with_banner(
                "register.html",
                error="Username already exists. Please choose another username."
            )

        return render_template_with_banner("successful-registration.html")

    @app.route('/add-credits', methods=['GET', 'POST'])
    def add_credits():
        if get_is_logged_in() is False:
            return redirect('/login')

        if request.method == 'GET':
            return render_template_with_banner("add-credits.html")

        amount = request.form.get('amount', '')
        payment_method = request.form.get('payment_method', '')

        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return render_template_with_banner(
                "add-credits.html",
                error="Credit amount must be a valid number."
            )

        if not math.isfinite(amount):
            return render_template_with_banner(
                "add-credits.html",
                error="Credit amount must be a valid number."
            )

        if amount <= 0:
            return render_template_with_banner(
                "add-credits.html",
                error="Credit amount must be greater than zero."
            )

        if round(amount, 2) != amount:
            return render_template_with_banner(
                "add-credits.html",
                error="Credit amount must have no more than two decimal places."
            )

        if payment_method not in ('visa', 'mastercard'):
            return render_template_with_banner(
                "add-credits.html",
                error="Please select a valid payment method."
            )

        user_id = get_user_id()

        connection: Connection = db.get_db()
        cursor: Cursor = connection.cursor()

        add_credits_query = """
        UPDATE User
        SET credits = ROUND(credits + ?, 2)
        WHERE id = ?;
        """

        cursor.execute(add_credits_query, [amount, user_id])
        connection.commit()

        cursor.execute(
            "SELECT credits FROM User WHERE id = ?;",
            [user_id]
        )
        updated_balance = cursor.fetchone()[0]

        return render_template_with_banner(
            "add-credits.html",
            success=f"${amount:.2f} successfully added to your account.",
            balance=updated_balance
        )

    @app.route('/')
    @app.route('/index')
    @app.route('/purchase')
    def purchase():

        buyer_id = get_user_id() if get_is_logged_in() else None
        select_unsold_textbooks = """
        SELECT DISTINCT Textbook.id, Textbook.title, Textbook.cost,
               Textbook.seller_id = ? AS is_own_listing
        FROM Textbook
        LEFT JOIN Purchase
        ON Purchase.textbook_id = Textbook.id
        WHERE Textbook.id NOT IN (SELECT Purchase.textbook_id FROM Purchase);
        """

        select_sold_textbooks = """
        SELECT DISTINCT Textbook.id, Textbook.title, Textbook.cost
        FROM Textbook
        LEFT JOIN Purchase
        ON Purchase.textbook_id = Textbook.id
        WHERE Textbook.id IN (SELECT Purchase.textbook_id FROM Purchase);
        """

        connection : Connection = db.get_db()
        cursor : Cursor = connection.cursor()

        cursor.execute(select_unsold_textbooks, [buyer_id])
        unsold_textbooks_query_result = cursor.fetchall()

        cursor.execute(select_sold_textbooks)
        sold_textbooks_query_result = cursor.fetchall()

        unsold_textbooks = []
        if unsold_textbooks_query_result is not None:
            unsold_textbooks = [dict(row) for row in unsold_textbooks_query_result]

        sold_textbooks = []
        if sold_textbooks_query_result is not None:
            sold_textbooks = [dict(row) for row in sold_textbooks_query_result]

        return render_template_with_banner(
            "purchase.html",
            unsold_textbooks = unsold_textbooks,
            sold_textbooks = sold_textbooks
        )

    @app.route("/payment")
    def payment():

        # redirect to login page if not logged in
        if get_is_logged_in() is False:
            return redirect('/login')

        textbook_id = request.args.get('textbook-id')

        if textbook_id is None:
            return "Textbook ID is required"

        try:
            textbook_id = int(textbook_id)
        except ValueError:
            return "Invalid textbook ID"

        connection : Connection = db.get_db()
        cursor : Cursor = connection.cursor()

        select_textbook_by_id = """
        SELECT Textbook.id, Textbook.title, Textbook.cost,
               Textbook.seller_id = ? AS is_own_listing
        FROM Textbook
        LEFT JOIN Purchase
        ON Purchase.textbook_id = Textbook.id
        WHERE Textbook.id NOT IN (SELECT Purchase.textbook_id FROM Purchase)
        AND Textbook.id = ?;
        """

        cursor.execute(select_textbook_by_id, [get_user_id(), textbook_id])
        current_textbook_query_results = cursor.fetchone()

        if current_textbook_query_results is None:
            return "Error in collecting textbook data"

        if current_textbook_query_results["is_own_listing"]:
            return "You cannot purchase your own textbook", 403

        session["textbook_id"] = textbook_id
        current_textbook = dict(current_textbook_query_results)

        return render_template_with_banner(
            "payment.html",
            current_textbook=current_textbook
        )

    @app.route('/successful-transaction', methods=['POST'])
    def successful_transaction():

        user_id = get_user_id()

        if user_id is None:
            return "User ID is required"

        try:
            user_id = int(user_id)
        except (TypeError, ValueError):
            return "Invalid User ID"

        connection : Connection = db.get_db()
        cursor : Cursor = connection.cursor()

        # verify user is in the system
        select_user_id_query = """
        SELECT User.id
        FROM User
        WHERE User.id = ?;
        """

        cursor.execute(select_user_id_query, [user_id])
        current_user_id = cursor.fetchone()

        if current_user_id is None:
            return "Invalid User ID"

        textbook_id = session.get("textbook_id")
        if textbook_id is None:
            return "Invalid Purchase"

        verify_textbook_purchase_query = """
        SELECT DISTINCT Textbook.id, Textbook.title, Textbook.cost, Textbook.seller_id
        FROM Textbook
        LEFT JOIN Purchase
        ON Purchase.textbook_id = Textbook.id
        WHERE Textbook.id NOT IN (SELECT Purchase.textbook_id FROM Purchase)
        AND Textbook.id = ?;
        """

        cursor.execute(verify_textbook_purchase_query, [textbook_id])
        verify_textbook_result = cursor.fetchone()

        # if book is in purchase table
        if verify_textbook_result is None:
            return "Invalid Purchase"

        # collect data about textbook
        textbook_cost = verify_textbook_result[2]
        textbook_seller_id = verify_textbook_result[3]

        if user_id == textbook_seller_id:
            return "You cannot purchase your own textbook", 403

        # verify user has enough credits
        get_buyer_credit_amount_query = """
        SELECT User.credits
        FROM User
        WHERE User.id = ?;
        """

        cursor.execute(get_buyer_credit_amount_query, [user_id])
        buyer_credit_amount = cursor.fetchone()[0]

        if buyer_credit_amount < textbook_cost:
            return "You do not have enough credits to purchase this textbook"

        # add textbook id to purchase table
        insert_textbook_into_purchase_table_query = """
        INSERT INTO Purchase
        VALUES (?, ?);
        """

        # remove credits from buyers account
        subtract_credits_from_buyer_query = """
        UPDATE User
        SET credits = ROUND(credits - ?, 2)
        WHERE id = ?;
        """

        cursor.execute(subtract_credits_from_buyer_query, [textbook_cost, user_id])

        # add credits to sellers account
        add_credits_to_seller_query = """
        UPDATE User
        SET credits = ROUND(credits + ?, 2)
        WHERE id = ?;
        """

        cursor.execute(add_credits_to_seller_query, [textbook_cost, textbook_seller_id])

        cursor.execute(insert_textbook_into_purchase_table_query, [user_id, textbook_id])
        connection.commit()

        return render_template_with_banner(
            "successful-transaction.html"
        )

    @app.route('/sell', methods=['GET', 'POST'])
    def sell():

        # redirect to login page if not logged in
        if get_is_logged_in() is False:
            return redirect('/login')

        # Display the sell form when the user visits the page
        if request.method == 'GET':
            return render_template_with_banner("sell.html")

        # Process the form when the user submits a textbook
        if request.method == 'POST':
            seller_id = get_user_id()

            if seller_id is None:
                # reject request
                return "Invalid user. Please log in."

            title = request.form.get('title')
            cost = request.form.get('cost')

            if title is None or not title.strip():
                return "Title is required"

            try:
                cost = float(cost)
            except (TypeError, ValueError):
                return "Invalid cost"

            if not math.isfinite(cost):
                return "Invalid cost"

            if cost < 0.01:
                return "Cost must be at least $0.01"

            connection: Connection = db.get_db()

            listing_created = create_listing(
                connection,
                seller_id,
                title,
                cost,
            )

            if not listing_created:
                return "Invalid User ID"

            # Show a confirmation page after the listing is successfully added
            return render_template_with_banner("sell2.html")

    @app.route('/review', methods=['GET'])
    def review():
        """Display a seller's textbook listings and their sale status."""

        # redirect to login page if not logged in
        if get_is_logged_in() is False:
            return redirect('/login')

        submitted_user_id = get_user_id()

        user_id = None
        error = None
        textbooks = []
        purchases = []

        # Read the User ID submitted through the review page's GET form.
        if submitted_user_id is not None:
            try:
                user_id = int(submitted_user_id)
            except ValueError:
                error = "User ID must be a number."
            else:
                connection: Connection = db.get_db()
                cursor: Cursor = connection.cursor()

                # Verify that the submitted User ID belongs to an existing user.
                cursor.execute(
                    "SELECT id FROM User WHERE id = ?;",
                    [user_id]
                )

                if cursor.fetchone() is None:
                    error = "User ID does not exist."
                else:
                    # Derive each listing's status from the Purchase table.
                    select_user_textbooks = """
                    SELECT
                        Textbook.id,
                        Textbook.title,
                        Textbook.cost,
                        CASE
                            WHEN EXISTS (
                                SELECT 1
                                FROM Purchase
                                WHERE Purchase.textbook_id = Textbook.id
                            )
                            THEN 'Sold'
                            ELSE 'For Sale'
                        END AS status
                    FROM Textbook
                    WHERE Textbook.seller_id = ?
                    ORDER BY Textbook.id;
                    """

                    cursor.execute(select_user_textbooks, [user_id])
                    textbooks = [
                        dict(row) for row in cursor.fetchall()
                    ]

                    select_user_purchases = """
                    SELECT
                        Textbook.id,
                        Textbook.title,
                        Textbook.cost,
                        Textbook.seller_id
                    FROM Purchase
                    JOIN Textbook
                    ON Purchase.textbook_id = Textbook.id
                    WHERE Purchase.user_id = ?
                    ORDER BY Textbook.id;
                    """

                    cursor.execute(select_user_purchases, [user_id])
                    purchases = [
                        dict(row) for row in cursor.fetchall()
                    ]

        return render_template_with_banner(
            "review.html",
            user_id=user_id,
            error=error,
            textbooks=textbooks,
            purchases=purchases
        )

    return app
