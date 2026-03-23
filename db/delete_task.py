
import sqlite3

def delete_task(db_name, task_id):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()  # обязательно фиксируем изменения