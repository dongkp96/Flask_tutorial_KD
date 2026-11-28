from flask_wtf import FlaskForm
#imports FlaskForm class to be base for user created form

from wtforms import StringField, PasswordField, BooleanField, DateField, SubmitField
#imports fields to be used in user's custom form
from wtforms.validators import DataRequired
#imports validator to allow for form field to require information


class CreateForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    dob = DateField("Date of birth", validators=[DataRequired()])
    remember_me = BooleanField("Remember me?")
    submit = SubmitField("Create Profile")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField("Remember me?")
    submit = SubmitField("Create Profile")