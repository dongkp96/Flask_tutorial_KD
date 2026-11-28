from app import app
#imports the Flask object named app from app package

from flask import render_template
from app.forms import CreateForm, LoginForm

@app.route("/")
def home():
    return render_template("index.html", title="Home")


@app.route("/create", methods = ['GET', 'POST'])
def create():
    form = CreateForm()
    return render_template("create-account.html", title="Create Account", form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()
    return render_template("login.html", title="Login to Account",form= form)