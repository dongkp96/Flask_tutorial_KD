import os
#Brings in python module for communicating with OS

basedir = os.path.abspath(os.path.dirname(__file__))
"""
works out the folder containing config.py 
1.__file__ = built in variable holding the path of the file currently running
2.os.path.dirname = strips the filename and keeps the folder
3.os.path.abspath = makes sure the result from 1 and 2 is full absolute path
"""

class Config:
    SECRET_KEY= os.environ.get('SECRET_KEY') or "hard-coded-key"

    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
          'sqlite:///' + os.path.join(basedir, 'app.db')
    """
    1.os.environ.get("DATABASE_URL") looks for an environment variable named that
    and returns the value or provides the default 
    2.os.path.join glues the folder and filename together using the separator
    default looks like this sqlite:///D:\dongk\COSC\Flask_tutorial\Flask2\app.db
    """

"""
Configuration variable is defined as a class variable inside the Config class
If more configuration variables is needed, more can be added to this
"""