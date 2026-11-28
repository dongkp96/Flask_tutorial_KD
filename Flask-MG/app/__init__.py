from flask import Flask
from config import Config
#style of import = package is lowercase, class is uppercase

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
#defines instance of the Flask class from Flask
#Since defined here, it is a member of the app package

app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)
#Creates objects representing the database and the database migration engine


from app import routes, models
#route imported at the bottom to avoid circular imports related to Flask applications