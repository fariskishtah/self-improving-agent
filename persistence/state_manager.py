import sqlite3
from pathlib import Path


DB_PATH = Path("agent_state.db")


class StateManager:
    def __init__(self, db_path: str = str(DB_PATH)) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    goal TEXT NOT NULL,
                    current_file_content TEXT,
                    iteration_number INTEGER NOT NULL,
                    status TEXT NOT NULL,
                    filename TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def create_session(self, goal: str) -> int:
        with self._connect() as conn:
            cursor = conn.execute("""
                INSERT INTO sessions (goal, current_file_content, iteration_number, status, filename)
                VALUES (?, ?, ?, ?, ?)
            """, (goal, "", 0, "created", ""))
            conn.commit()
            return cursor.lastrowid

    def save_state(
        self,
        session_id: int,
        goal: str,
        current_file_content: str,
        iteration_number: int,
        status: str,
        filename: str,
    ) -> None:
        with self._connect() as conn:
            conn.execute("""
                UPDATE sessions
                SET goal = ?, current_file_content = ?, iteration_number = ?, status = ?, filename = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (goal, current_file_content, iteration_number, status, filename, session_id))
            conn.commit()

    def load_state(self, session_id: int):
        with self._connect() as conn:
            row = conn.execute("""
                SELECT id, goal, current_file_content, iteration_number, status, filename
                FROM sessions
                WHERE id = ?
            """, (session_id,)).fetchone()

        if not row:
            return None

        return {
            "id": row[0],
            "goal": row[1],
            "current_file_content": row[2],
            "iteration_number": row[3],
            "status": row[4],
            "filename": row[5],
        }

    def list_sessions(self):
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT id, goal, iteration_number, status, updated_at
                FROM sessions
                ORDER BY id DESC
            """).fetchall()

        return [
            {
                "id": row[0],
                "goal": row[1],
                "iteration_number": row[2],
                "status": row[3],
                "updated_at": row[4],
            }
            for row in rows
        ]
