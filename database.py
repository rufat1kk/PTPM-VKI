import sqlite3


class TriangleDatabase:
    """Класс работы с БД SQLite."""

    def __init__(self, db_path="triangles.db"):
        self.db_path = db_path
        self._create_table()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        conn = self._connect()
        try:
            with conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS triangles (
                        a REAL,
                        b REAL,
                        c REAL,
                        type TEXT,
                        error TEXT,
                        PRIMARY KEY (a, b, c)
                    )
                """)
        finally:
            conn.close()

    def add(self, a, b, c, triangle_type, error):
        conn = self._connect()
        try:
            with conn:
                conn.execute(
                    "INSERT OR REPLACE INTO triangles (a, b, c, type, error) VALUES (?, ?, ?, ?, ?)",
                    (a, b, c, triangle_type, error),
                )
        finally:
            conn.close()

    def get(self, a, b, c):
        conn = self._connect()
        try:
            cur = conn.execute(
                "SELECT type, error FROM triangles WHERE a=? AND b=? AND c=?",
                (a, b, c),
            )
            return cur.fetchone()
        finally:
            conn.close()

    def delete(self, a, b, c):
        conn = self._connect()
        try:
            with conn:
                conn.execute(
                    "DELETE FROM triangles WHERE a=? AND b=? AND c=?", (a, b, c)
                )
        finally:
            conn.close()