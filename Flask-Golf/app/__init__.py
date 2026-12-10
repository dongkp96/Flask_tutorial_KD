from flask import Flask
from config import Config
#imports Config class from Config.py at root level
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

app = Flask(__name__)
app.config.from_object(Config)
db= SQLAlchemy(app)
#represents the database
migrate = Migrate(app, db)
#represents the datamigration engine 
login = LoginManager(app)
login.login_view = 'login'

from app import routes, models
"""
routes = holds view functions
models = holds the database models/DB structure
"""