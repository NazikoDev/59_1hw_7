import sqlite3
from config import path_db
from db.queries import *

def connect():
    return sqlite3.connect(path_db)

def init_db():
    with connect() as conn:
        conn.execute(CREATE_TABLE_TASK)
        conn.commit()

def add_task(task):
    with connect() as conn:
        conn.execute(INSERT_TASK, (task,))
        conn.commit()

def get_tasks(filter_type="all"):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "completed":
        cursor.execute("SELECT id, task, completed FROM tasks WHERE completed = 1")
    elif filter_type == "active":
        cursor.execute("SELECT id, task, completed FROM tasks WHERE completed = 0")
    else:
        cursor.execute("SELECT id, task, completed FROM tasks")

    return cursor.fetchall()
