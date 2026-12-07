from flask import Flask
from flask import render_template
from flask import request
from flask import session
import database_manager as dbHandler
import sqlite3


app = Flask(__name__)
app.secret_key = "Subscribe"
@app.route("/index.html", methods=["GET"])
@app.route("/", methods=["POST", "GET"])

def index():
    expansion = request.args.get('expansion')
    sort = request.args.get('sort')
    if expansion:
        data = dbHandler.listSetByExpansion(expansion)
    elif sort:
        data = dbHandler.sortSetByCards(sort)
    else:
        data = dbHandler.listSet()
    


    return render_template("/index.html", content=data)



@app.route('/add.html', methods=['POST', 'GET'])
def add():
    """
    Handle the contact form page.
    GET request: Display empty form
    POST request: Process form submission with error handling
    """
    if request.method == 'POST':
        # Extract form data
        email = request.form['email']
        name = request.form['name']

        # Try to insert into database
        try:
            dbHandler.insertContact(email, name)
            # Success! Show confirmation
            session['subscribed'] = True
            return render_template('/add.html', is_done=True)

        except sqlite3.IntegrityError:
            # Duplicate email - show error message
            error_message = "You're already subscribed!"
            session['subscribed'] = True
            return render_template('/add.html', error=error_message, email=email, name=name)

    else:
        # GET request - display empty form
        return render_template('/add.html')

if __name__ == '__main__':
  app.run(debug=True, host='0.0.0.0', port=5000)

