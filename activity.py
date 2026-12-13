
import sqlite3

DATABASE = "cloudops.db"


def create_activity_table():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def log_activity(activity):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO activity_history (activity)
        VALUES (?)
    """, (activity,))

    connection.commit()
    connection.close()


def get_activities():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM activity_history
        ORDER BY created_at DESC
    """)

    activities = cursor.fetchall()
    connection.close()

    return activities
