import mysql.connector
from .config import Config

def connection():
    return mysql.connector.connect(**Config)