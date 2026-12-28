# app.py
from flask import render_template
import connexion

app = connexion.FlaskApp(__name__)
app.add_api("swagger.yml")
flask_app = app.app


@flask_app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)