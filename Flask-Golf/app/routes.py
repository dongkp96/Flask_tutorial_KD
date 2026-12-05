from app import app
#imports the app object variable from __init__py
from flask import render_template, redirect, url_for, request
from app.forms import LoginForm, RegistrationForm

@app.route('/')
@app.route('/index')
def home():
    return render_template("index.html", title="My Golf Tracker")

@app.route('/login')
def login():
    form = LoginForm()
    return render_template("login.html", title='Golfer Sign in', form=form)

@app.route("/registration")
def registration():
    return "registration holder"

@app.route('/dashboard')
def dashboard():
    return "dashboard holder"