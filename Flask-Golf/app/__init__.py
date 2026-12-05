from flask import Flask
from config import Config
#imports Config class from Config.py at root level

app = Flask(__name__)
app.config.from_object(Config)

from app import routes