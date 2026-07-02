import os
from langchain_core.tools import tool
from database.db_utils import execute_sql

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "hospitals.db")


@tool
def hospitals_tool(sql_query: str) -> str:
    """
    Query Bangladesh hospitals database.
    Returns hospitals, beds, doctors, facilities information.
    """

    result = execute_sql(DB_PATH, sql_query)
    return str(result)