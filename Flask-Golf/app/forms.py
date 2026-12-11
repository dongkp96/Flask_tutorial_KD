from flask_wtf import FlaskForm
#imports base class for forms
from wtforms import StringField, DateField, PasswordField, BooleanField, SubmitField
#imports the fields you want to use for the forms you are building
from wtforms.validators import DataRequired, ValidationError, Email, EqualTo
import sqlalchemy as sa
from app import db
from app.models import User

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField("Remember me")
    submit= SubmitField("Sign in")

class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    first_name = StringField("First Name", validators=[DataRequired()])
    last_name = StringField("Last Name", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    password2 = PasswordField("Repeat Password", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Register Golfer")

    def validate_username(self, username):
        user=db.session.scalar(sa.select(User).where(User.username == username.data))
        if user is not None:
            raise ValidationError("Username has been taken. Please use a different username")
    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user is not None:
            raise ValidationError("Email has been taken. Please use a different username")
