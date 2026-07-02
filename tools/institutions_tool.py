from langchain.tools import tool
from database.db_utils import execute_sql

DB_PATH = "database/institutions.db"


@tool
def query_institutions_database(sql_query: str) -> str:
    """
    Query the Bangladesh institutions database using a SQL query.
    Useful for finding universities, colleges, schools, government institutions, and other educational organizations.
    """

    result = execute_sql(DB_PATH, sql_query)

    return str(result)