from typing import Optional
import sqlalchemy as sa
#includes general purpose DB functions/classes 
import sqlalchemy.orm as so
#provides the support for using models
from app import db
#brings the SQLalchemy DB object created in __init__.py
from datetime import datetime, timezone
#allows for datetime and timezone from datetime module
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import login
#imports the LoginManager object from __init__.py
from hashlib import md5


@login.user_loader
def load_user(id):
    """
    decorator for the manager object to help load a user
    (str) id argument = needs to be typecasted into int to be used
    with db
    """
    return db.session.get(User, int(id))


class User(UserMixin, db.Model):
    """
    User class to represent user stored in the DB
    Inherits from db.Model = serves as base class for all models in Flask-SQLAlchemy
    """

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def avatar(self, size):
        digest = md5(self.email.lower().encode('utf-8')).hexdigest()
        return f'https://www.gravatar.com/avatar/{digest}?d=identicon&s={size}'


    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique =True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

    posts: so.WriteOnlyMapped['Post'] = so.relationship(back_populates= 'author')
    #This isn't a DB field, but a high-level view of the relationship between users and post
    #WriteOnlyMapped defines posts as a collection of Post objects
    about_me: so.Mapped[Optional[str]] = so.mapped_column(sa.String(140))
    last_seen: so.Mapped[Optional[datetime]] = so.mapped_column(default = lambda: datetime.now(timezone.utc))

    """
    These are field variables that will serve as the columns created in the DB table
    1.The labels on the Left serve as column names
    2.so.Mapped[int] = is a type declaration and defines the type of column and also makes the values required/non-nullable (so.Mapped is a generic type)
    -Optional in the type declaration makes it nullable such as password_hash
    3.so.mapped_column() function helps to define the column type and give it additional configuration
    """
    def __repr__(self):
        return '<User {}'.format(self.username)
    #Instructs python how to print objects of this class

class Post(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    #sets primary key
    body: so.Mapped[str] = so.mapped_column(sa.String(140))
    timestamp: so.Mapped[datetime] = so.mapped_column(index=True, default=lambda:datetime.now(timezone.utc))
    #gives a default time for timestamp if not, UTC dates/times is what you want to work with

    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    #initializes foreign key, index =true makes DB create an index for the key

    author: so.Mapped[User] = so.relationship(back_populates ='posts')
    #initialized as a relationship between User and Posts
    """
    so.relationship() = model class that represents the otherside
    of the relationship. needs a string when the class is defined later in the module
    back_populates arguments reference the relationship attribute
    on the other side 
    """

    def __repr__(self):
        return '<Post {}'.format(self.body)
