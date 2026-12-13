
import sqlite3

DATABASE = "cloudops.db"


def create_database():
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("CloudOps Sentinel database created successfully!")


def add_incident(description, severity):
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incidents (description, severity)
        VALUES (?, ?)
    """, (description, severity))

    connection.commit()
    connection.close()


def get_incidents():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM incidents
        ORDER BY created_at DESC
    """)

    incidents = cursor.fetchall()
    connection.close()

    return incidents


def update_incident_status(incident_id, new_status):
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE incidents
        SET status = ?
        WHERE id = ?
    """, (new_status, incident_id))

    connection.commit()
    connection.close()
def get_active_incident_count():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM incidents
        WHERE status != 'Resolved'
    """)

    count = cursor.fetchone()[0]
    connection.close()

    return count

def active_incident_exists(description):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM incidents
        WHERE description = ?
        AND status != 'Resolved'
    """, (description,))

    count = cursor.fetchone()[0]
    connection.close()

    return count > 0
