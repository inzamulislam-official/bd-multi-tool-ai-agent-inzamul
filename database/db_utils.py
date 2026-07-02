import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "database"


def execute_sql(db_name, sql_query):
    """
    Execute an SQL query on the specified SQLite database.
    """

    db_path = DB_DIR / db_name

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute(sql_query)
        results = cursor.fetchall()

        conn.close()

        return results

    except Exception as e:
        return f"Error: {e}"