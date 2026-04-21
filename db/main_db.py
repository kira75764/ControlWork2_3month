import sqlite3
from config import DB_NAME

def connect():
    return sqlite3.connect(DB_NAME)