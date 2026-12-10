from app import app
#imports the app object variable from __init__py
from flask import render_template, redirect, url_for, request
from app.forms import LoginForm, RegistrationForm
from app import db
from app.models import User
from flask_login import current_user, login_user, logout_user, login_required
import sqlalchemy as sa
from urllib.parse import urlsplit

@app.route('/')
@app.route('/index')
def home():
    return render_template("index.html", title="My Golf Tracker")

@app.route('/login', methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        #Checks if user is logged in and if they are then they are not allowed to go to login page
        #current_user is variable from flask-login that obtains the user object of the client of the current request
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data)
        )
        #Queries the database for the username
        if user is None or not user.check_password(form.password.data):
            return redirect(url_for('login'))
        #If no user with that username or wrong password, goes back to login page
        login_user(user, remember=form.remember_me.data)
        #function that registers the user as logged in = sets current_user variable to this user
        next_page = request.args.get('next')
        if not next_page or url.split(next_page).netloc != '':
            next_page = url_for('dashboard')
        return redirect(next_page)
    return render_template("login.html", title='Golfer Sign in', form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("index"))


@app.route("/registration", methods=["GET", "POST"])
def registration():
    form = RegistrationForm()
    if form.validate_on_submit():
        return redirect(url_for("login"))
    return render_template("registration.html", title="Golfer Registration", form=form)

@app.route('/dashboard')
@login_required
def dashboard():
    return "dashboard holder"