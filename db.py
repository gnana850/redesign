import sqlite3
from datetime import datetime, timezone


DATABASE_NAME = "room_reimagine.db"


def connect_db():
    """Create a SQLite connection with foreign keys enabled."""
    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    """Create the PROJECT REIMAGINE tables when they do not exist."""
    connection = connect_db()
    try:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                display_name TEXT NOT NULL,
                role TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS chat_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                room_type TEXT,
                theme TEXT NOT NULL,
                budget_min INTEGER,
                budget_max INTEGER,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (session_id) REFERENCES chat_sessions(id)
            );

            CREATE TABLE IF NOT EXISTS redesign_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER NOT NULL,
                photo_name TEXT,
                room_description TEXT NOT NULL,
                theme TEXT NOT NULL,
                budget_min INTEGER NOT NULL,
                budget_max INTEGER NOT NULL,
                tool_used INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (session_id) REFERENCES chat_sessions(id)
            );

            CREATE TABLE IF NOT EXISTS document_chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_name TEXT NOT NULL,
                chunk_text TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        connection.commit()
    finally:
        connection.close()


def utc_timestamp():
    """Return a UTC timestamp suitable for database rows."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def insert_sample_user(display_name="Sample Student", role="Student"):
    """Insert the sample user once and return its id."""
    connection = connect_db()
    try:
        row = connection.execute(
            "SELECT id FROM users WHERE display_name = ? AND role = ?",
            (display_name, role),
        ).fetchone()
        if row:
            return row[0]

        cursor = connection.execute(
            "INSERT INTO users (display_name, role, created_at) VALUES (?, ?, ?)",
            (display_name, role, utc_timestamp()),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def create_chat_session(user_id, title, theme, room_type=None, budget_min=None, budget_max=None):
    """Create a chat session and return its id."""
    connection = connect_db()
    try:
        cursor = connection.execute(
            """
            INSERT INTO chat_sessions
                (user_id, title, room_type, theme, budget_min, budget_max, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                title,
                room_type,
                theme,
                budget_min,
                budget_max,
                utc_timestamp(),
            ),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def get_chat_session(session_id):
    """Read one chat session by id."""
    connection = connect_db()
    connection.row_factory = sqlite3.Row
    try:
        row = connection.execute(
            "SELECT * FROM chat_sessions WHERE id = ?",
            (session_id,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        connection.close()


def get_chat_sessions():
    """Read chat sessions ordered by newest first."""
    connection = connect_db()
    connection.row_factory = sqlite3.Row
    try:
        rows = connection.execute(
            "SELECT * FROM chat_sessions ORDER BY created_at DESC, id DESC"
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def save_chat_message(session_id, role, content):
    """Save one user or assistant message for a chat session."""
    if role not in ("user", "assistant"):
        raise ValueError("Role must be 'user' or 'assistant'.")

    connection = connect_db()
    try:
        cursor = connection.execute(
            """
            INSERT INTO chat_messages (session_id, role, content, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (session_id, role, content, utc_timestamp()),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def get_chat_messages(session_id):
    """Read one session's messages in chronological order."""
    connection = connect_db()
    connection.row_factory = sqlite3.Row
    try:
        rows = connection.execute(
            """
            SELECT id, session_id, role, content, created_at
            FROM chat_messages
            WHERE session_id = ?
            ORDER BY created_at ASC, id ASC
            """,
            (session_id,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def close_chat_session(session_id):
    """Delete a chat session and all of its chat/request rows."""
    connection = connect_db()
    try:
        connection.execute(
            "DELETE FROM redesign_requests WHERE session_id = ?",
            (session_id,),
        )
        connection.execute(
            "DELETE FROM chat_messages WHERE session_id = ?",
            (session_id,),
        )
        cursor = connection.execute(
            "DELETE FROM chat_sessions WHERE id = ?",
            (session_id,),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()
