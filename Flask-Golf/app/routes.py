from app import app
#imports the app object variable from __init__py
from flask import render_template, redirect, url_for, request, flash
from app.forms import LoginForm, RegistrationForm, EditProfileForm, AddCourseForm, CourseSearchForm
from app import db
from app.models import User, Course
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
        return redirect(url_for('dashboard', username = current_user.username))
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
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('dashboard', username =user.username)
        return redirect(next_page)
    return render_template("login.html", title='Golfer Sign in', form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("home"))


@app.route("/registration", methods=["GET", "POST"])
def registration():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard', username = current_user.username))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username = form.username.data, email = form.email.data, first_name = form.first_name.data, last_name = form.last_name.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Congrats, you have created a my golf tracker profile")
        return redirect(url_for('login'))
    return render_template("registration.html", title="Golfer Registration", form=form)

@app.route('/dashboard/<username>')
@login_required
def dashboard(username):
    user = db.first_or_404(sa.select(User).where(User.username == username))

    return render_template("dashboard.html", user=user)

@app.route("/edit_profile")
@login_required
def edit_profile():
    form = EditProfileForm(current_user.username, current_user.email)
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.email = form.email.data
        db.session.commit()
        return redirect(url_for('edit_profile'))
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.first_name.data = current_user.first_name
        form.last_name.data = current_user.last_name
        form.email.data = current_user.email
    return render_template('edit_profile.html', title='Edit Profile', form=form)

@app.route("/add_course", methods=['GET', 'POST'])
@login_required
def add_course():
    form = AddCourseForm()
    if form.validate_on_submit():
        course = Course(name = form.name.data, street = form.street.data, city = form.city.data,
                        state_province = form.state_province.data, country = form.country.data,
                         holes = form.holes.data, green_fee = form.green_fee.data )
        db.session.add(course)
        db.session.commit()
        flash("Congrats, you've added a course successfully")
        redirect(url_for('dashboard', username = current_user.username))
    return render_template("add_course.html", form = form)



@app.route('/search_courses')
@login_required
def search_courses():
    form = CourseSearchForm(formdata=request.args)
    #uses formdata = request.args because its GET request
    courses = []
    if 'searched' in request.args and form.validate():
        #validate() is used because this is a GET request
        search_columns = {
            'city':Course.city,
            'state': Course.state_province,
            'country': Course.country
        }
        #needed because SQLAlchemy does not recognize strings, but needs specific columns
        column = search_columns[form.category.data]
        query = sa.select(Course).where(column.ilike(f%{form.searched.data}))
        courses = db.session.scalars(query).all()
    return render_template('courses.html', form=form, courses=courses)


