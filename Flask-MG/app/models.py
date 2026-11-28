from typing import Optional
import sqlalchemy as sa
#includes general purpose DB functions/classes 
import sqlaclehmy.orm as so
#provides the support for using models
from app import db
#brings the SQLalchemy DB object created in __init__.py

class User(db.Model):
    """
    User class to represent user stored in the DB
    Inherits from db.Model = serves as base class for all models in Flask-SQLAlchemy
    """


    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique =True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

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