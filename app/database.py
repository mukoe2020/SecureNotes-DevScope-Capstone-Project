import os
import sqlite3

# Where the SQLite file lives. In AWS this is set to /tmp/notes.db, the only writable
# folder, because the container's filesystem is read-only. Locally it defaults to notes.db.
DATABASE_NAME = os.getenv("DATABASE_PATH", "notes.db")


def get_connection():
    """Open a connection to the database. Rows can be read by column name, like row["title"]."""
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Create the notes table if it doesn't exist yet."""
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Runs once when the app starts, so the table always exists before any request.
create_table()