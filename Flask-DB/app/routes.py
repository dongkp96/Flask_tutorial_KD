from app import app
#imports the Flask object named app from app package

from flask import render_template

@app.route("/")
def home():
    return render_template("index.html", title="Home")

