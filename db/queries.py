import sqlite3
from datetime import datetime

def add_task(db_name, title):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO tasks (title, date)
    VALUES (?, ?)
    """, (title, current_date))

    conn.commit()
    cursor.close()
    conn.close()

def get_tasks(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, date FROM tasks")
    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    return tasks