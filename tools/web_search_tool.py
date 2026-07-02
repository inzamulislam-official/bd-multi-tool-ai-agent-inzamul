from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """
    Use for general knowledge questions and external information.
    """
    return f"Web search requested for: {query}"


web_search_tool = web_search