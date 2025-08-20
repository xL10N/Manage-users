
import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "Your-hardcoded-key"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or \
                              "sqlite:///" + os.path.join(basedir, "app.db")
    SQLALCHEMY_TRACK_MOD = os.environ.get("SQLALCHEMY_TRACK_MOD") or False