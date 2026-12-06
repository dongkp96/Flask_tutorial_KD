from app import app
#imports the app object variable from __init__py
from flask import render_template, redirect, url_for, request
from app.forms import LoginForm, RegistrationForm

@app.route('/')
@app.route('/index')
def home():
    return render_template("index.html", title="My Golf Tracker")

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        return redirect(url_for("dashboard"))
    return render_template("login.html", title='Golfer Sign in', form=form)

@app.route("/registration", methods=["GET", "POST"])
def registration():
    form = RegistrationForm()
    if form.validate_on_submit():
        return redirect(url_for("login"))
    return render_template("registration.html", title="Golfer Registration", form=form)

@app.route('/dashboard')
def dashboard():
    return "dashboard holder"