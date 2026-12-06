"""
This file/module serves as the code to define the 
classes for the data models to be used for the application
"""
from typing import Optional
import sqlalchemy as sa
#includes the general functions for db use
import sqlalchemy.orm as so
#provides support for using models
from app import db
#imports DB from app __init__.py

class User(db.Model):
    """
    So.mapped generic type = defines the type of data of the column
    So.mapped_column, assigned to each column to provide additional configuration
    """
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    #sets ID as primary key
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True,
                                                unique=True)
    #Sets usernames to be unique and also indexing for faster speeds in DB
    first_name: so.Mapped[str] = so.mapped_column(sa.String(64))
    last_name: so.Mapped[str]= so.mapped_column(sa.String(64))
    password_hash: so.Mapped[str] = so.mapped_column(sa.String(256))


def __repr__(self):
    return '<User {}>'.format(self.username)


class Course(db.Model):
    id: so.Mapped[int]= so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(128))
    street: so.Mapped[str] = so.mapped_column(sa.String(128))
    city: so.Mapped[str]= so.mapped_column(sa.String(64))
    state_province: so.Mapped[str] = so.mapped_column(sa.String(64))
    country: so.Mapped[str] = so.mapped_column(sa.String(64))
    holes: so.Mapped[int] = so.mapped_column()
    green_fee: so.Mapped[float] = so.mapped_column()

def __repr__(self):
    return f'<Course {self.name} , {self.street}, {self.city}, {self.state_province}'