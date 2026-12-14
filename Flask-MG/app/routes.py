"""
This file serves as the routes file containing the view functions for the application
"""

from app import app
#imports the app variable containing the Flask instance from __init__.py
from flask import render_template, redirect, url_for, request
from app.forms import LoginForm, RegistrationForm, EditProfileForm
from flask_login import current_user, login_user, logout_user, login_required
from app import db 
from app.models import User
import sqlalchemy as sa
from urllib.parse import urlsplit
from datetime import datetime, timezone

@app.before_request
#This decorator indicates this to be ran before the view function
def before_request():
    if current_user.is_authenticated:
        current_user.last_seen = datetime.now(timezone.utc)
        db.session.commit()


@app.route("/")
@app.route("/index")
@login_required
def home():
    return render_template("index.html")

@app.route("/login", methods = ["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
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
        next_page = request.args.get('next')
        #obtains the next string query by taking the request variable and get its args
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('home')
        return(redirect(url_for('home')))
    return render_template("login.html", title = "log in", form = form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username = form.username.data, email= form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('user', username = user.username))
    return render_template('register.html', title='Register', form=form) 

@app.route('/user/<username>')
@login_required
def user(username):
    user = db.first_or_404(sa.select(User).where(User.username == username))
    posts =[
        {'author': user, 'body': 'Test post 1'},
        {'author': user, 'body': 'Test post 2'}
    ]

    return render_template("user.html", user = user, posts=posts)

@app.route("/edit_profile", methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = EditProfileForm()
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.about_me = form.about_me.data
        db.session.commit()
        return redirect(url_for('edit_profile'))
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.about_me.data = current_user.about_me
    return render_template("edit_profile.html", title='Edit Profile', form=form)