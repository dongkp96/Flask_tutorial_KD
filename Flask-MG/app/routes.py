"""
This file serves as the routes file containing the view functions for the application
"""

from app import app
#imports the app variable containing the Flask instance from __init__.py
from flask import render_template, redirect, url_for
from app.forms import LoginForm
from flask_login import current_user, login_user, logout_user
from app import db 
from app.models import User
import sqlalchemy as sa


@app.route("/")
@app.route("/index")
def home():
    return render_template("index.html")

@app.route("/login", methods = ["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
        #deals with situation where the user is already logged in
    form = LoginForm()
    if form.validate_on_submit():
        user=db.session.scalar(
            sa.select(User).where(User.username == form.username.data)
        )
        #loads user from the database
        #where() clause find users with the given username 
        #db.session.scalar() returns the object or None
        if user is None or not user.check_password(form.password.data):
            return redirect(url_for('login'))
        #checks if the password is valid and matches 
        login_user(user, remember=form.remember_me.data)
        #logs the user in and sets the current_user variable to that user
        return(redirect(url_for('index')))
    return render_template("login.html", title = "log in", form = form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('index'))

