from flask_wtf import FlaskForm
#imports base class for forms
from wtforms import StringField, DateField, PasswordField, BooleanField, SubmitField, IntegerField, FloatField, SelectField
#imports the fields you want to use for the forms you are building
from wtforms.validators import DataRequired, ValidationError, Email, EqualTo, InputRequired, NumberRange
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

class EditProfileForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    first_name = StringField("First Name", validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    submit = SubmitField("Submit Changes")

    def __init__(self, original_username, original_email, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.original_username = original_username
        self.original_email = original_email

    def validate_username(self, username):
        if username.data != self.original_username:
            user = db.session.scalar(sa.select(User).where(
                User.username == username.data
            ))
            if user is not None:
                raise ValidationError('Please use a different username')
            
    def validate_email(self, email ):
        if email.data != self.original_email:
            user = db.session.scalar(sa.select(User).where(
                User.email == email.data
            ))
            if user is not None:
                raise ValidationError('Please use a different email')

class AddCourseForm(FlaskForm):
    name = StringField("Course Name", validators=[DataRequired()])
    street = StringField("Street Address", validators=[DataRequired()])
    city = StringField('City', validators=[DataRequired()])
    state_province = StringField("State/Province", validators=[DataRequired()])
    country = StringField("Country", validators=[DataRequired()])
    holes = IntegerField("Number of Holes", validators=[InputRequired(), NumberRange(min=1, max =18)])
    green_fee = FloatField("Green Fee", validators=[InputRequired(), NumberRange(min=0)])
    submit = SubmitField('Add Course')

class CourseSearchForm(FlaskForm):
    searched = StringField("Find", validators=[DataRequired()])
    category = SelectField('Category', choices =[
        'city', 'state', 'country'
    ])
    submitField = SubmitField('Search')

