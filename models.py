from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

class Phone(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    brand = db.Column(db.String(100))
    price = db.Column(db.Integer)

    image = db.Column(db.String(200))
    ram = db.Column(db.String(50))
    storage = db.Column(db.String(50))
    cpu = db.Column(db.String(100))
    battery = db.Column(db.String(50))