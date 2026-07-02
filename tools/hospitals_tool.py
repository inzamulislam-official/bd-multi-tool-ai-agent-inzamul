from pathlib import Path
from langchain.tools import tool

from database.db_utils import execute_query


BASE_DIR = Path(__file__).resolve().parent.parent

HOSPITAL_DB = BASE_DIR / "database" / "hospitals.db"


def format_results(results):

    if not results:
        return "No matching hospital data found."

    response = []

    for index, row in enumerate(results, start=1):

        row_text = ", ".join(str(item) for item in row)

        response.append(f"{index}. {row_text}")

    return "\n".join(response)


@tool
def hospitals_db_tool(sql_query: str) -> str:
    """
    Use this tool to query the Bangladesh Hospitals database.

    Suitable for:
    - Hospital names
    - Locations
    - Bed capacity
    - Facilities
    - Hospital information
    """

    try:

        results = execute_query(
            HOSPITAL_DB,
            sql_query
        )

        return format_results(results)

    except Exception as e:

        return f"Database Error: {str(e)}"