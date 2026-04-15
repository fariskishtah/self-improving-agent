import sqlite3
from pathlib import Path


DB_PATH = Path("agent_memory.db")


class FailureMemory:
    def __init__(self, db_path: str = str(DB_PATH)) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS failures (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    error_text TEXT NOT NULL,
                    context TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def store(self, error_text: str, context: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO failures (error_text, context) VALUES (?, ?)",
                (error_text, context),
            )
            conn.commit()

    def retrieve(self, error_text: str, n: int = 3):
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT error_text, context, created_at
                FROM failures
                WHERE error_text LIKE ?
                ORDER BY id DESC
                LIMIT ?
            """, (f"%{error_text[:40]}%", n)).fetchall()

        return [
            {
                "error_text": row[0],
                "context": row[1],
                "created_at": row[2],
            }
            for row in rows
        ]
