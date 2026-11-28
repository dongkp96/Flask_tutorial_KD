import os
#imports the python module that allows python to communicate with the OS

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "hard-coded-default"