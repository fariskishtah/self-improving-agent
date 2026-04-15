import sqlite3
from pathlib import Path


DB_PATH = Path("agent_memory.db")


class SuccessMemory:
    def __init__(self, db_path: str = str(DB_PATH)) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS successes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    goal TEXT NOT NULL,
                    solution_code TEXT NOT NULL,
                    iteration_count INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def store(self, goal: str, solution_code: str, iteration_count: int) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO successes (goal, solution_code, iteration_count) VALUES (?, ?, ?)",
                (goal, solution_code, iteration_count),
            )
            conn.commit()

    def query_by_goal(self, goal: str):
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT goal, solution_code, iteration_count, created_at
                FROM successes
                WHERE goal LIKE ?
                ORDER BY id DESC
            """, (f"%{goal}%",)).fetchall()

        return [
            {
                "goal": row[0],
                "solution_code": row[1],
                "iteration_count": row[2],
                "created_at": row[3],
            }
            for row in rows
        ]
