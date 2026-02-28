import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'booknest-secret-key-2025')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///booknest.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
