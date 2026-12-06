import os
#imports module that allows python to communicate with os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or 'golf-app'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or "sqlite:///" + os.path.join(basedir, 'app.db')
    #taking the DB URL from Database_URL variable or defaulting to app.db located in the main app directory = stored in basedir