from flask_wtf import FlaskForm
#imports flask form class base from flask_wtf to extend for LoginForm class

from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField
"""
Imports the classes that represents the field types for the form. 
This is done because Flask-WTF does not provide customized field types
"""

from wtforms.validators import DataRequired, Email, ValidationError, EqualTo, Length
#imports validator for datarequired = ensures field is not empty

from app import db
from app.models import User
import sqlalchemy as sa


class LoginForm(FlaskForm):
    username = StringField('Username', validators = [DataRequired()])
    password = PasswordField('Password', validators = [DataRequired()])
    remember_me = BooleanField('Remember me')
    submission = SubmitField("Sign in")

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(
            User.username == username.data))
        if user is not None:
            raise ValidationError('Please use a different username.')

    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(
            User.email == email.data))
        if user is not None:
            raise ValidationError('Please use a different email address.')

class EditProfileForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    about_me = TextAreaField("About me", validators=[Length(min=0, max=140)])
    submit = SubmitField("Submit")
    