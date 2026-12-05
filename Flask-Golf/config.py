import os
#imports module that allows python to communicate with os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or 'golf-app'