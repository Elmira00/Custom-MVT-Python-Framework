import sqlite3
from typing import Any, Tuple, List

class Database:
    def __init__(self, db_name: str = "db.sqlite3"):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row

    def get_connection(self) -> sqlite3.Connection:
        return self.conn

    def execute(self, query: str, params: Tuple[Any, ...] = ()) -> sqlite3.Cursor:
        cursor = self.conn.cursor()
        try:
            cursor.execute(query, params)
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e
        return cursor

    def fetch_all(self, query: str, params: Tuple[Any, ...] = ()) -> List[sqlite3.Row]:
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()

db = Database()