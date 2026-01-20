
import sqlite3
from contextlib import contextmanager

_connection = None

def get_db():
    """Returns a cached database connection for better performance"""
    global _connection
    if _connection is None:
        _connection = sqlite3.connect("fest.db", check_same_thread=False)
        _connection.row_factory = sqlite3.Row
    return _connection
