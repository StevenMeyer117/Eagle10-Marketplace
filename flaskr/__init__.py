import os

from flask import Flask, render_template, request
from flaskr.sell import get_seller_id


def create_app(test_config=None):
    # create and configure the app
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

    @app.route('/')
    @app.route('/index')
    def index():
        return render_template(
            "index.html"
        )
    
    # stand in for textbooks
    unsold_textbooks = [
        {
            "id": 1,
            "name": "Cryptography Theory & Practice",
            "cost": "90.00"
        },
        {
            "id": 2,
            "name": "Introduction to Algorithms",
            "cost": "120.50"
        },
        {
            "id": 3,
            "name": "Operating System Concepts",
            "cost": "105.75"
        },
        {
            "id": 4,
            "name": "Computer Networks",
            "cost": "98.00"
        },
    ]
    
    # stand in for user_id
    
    import random
    user_id = random.randint(0,10)
    
    @app.route('/purchase')
    def purchase():
        
        return render_template(
            "purchase.html",
            unsold_textbooks = unsold_textbooks
        )
    
    @app.route("/payment")
    def payment():
        
        textbook_id = request.args.get('textbook-id')
        textbook_id = int(textbook_id)
        
        current_textbook = None
        
        # can be replaced with SQL
        for textbook in unsold_textbooks:
            if textbook_id == textbook["id"]:
                current_textbook = textbook
                break
        
        if current_textbook == None:
            return "Error in collecting textbook data" # an error page here?
            
        return render_template(
            "payment.html",
            user_id = user_id,
            current_textbook=current_textbook
        )

    @app.route('/sell', methods=['POST'])
    def sell():
        # get request
        # sell_data = request.args.get('sell')
        
        # post request
        sell_data = request.form.get('sell')
        sell_name = get_seller_id(sell_data)
        
        return render_template(
            "sell.html",
            sell_name=sell_name
        )

    from . import db
    db.init_app(app)

    return app
