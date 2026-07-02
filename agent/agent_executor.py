from langchain_community.llms import Ollama

from tools.institutions_tool import institutions_tool
from tools.hospitals_tool import hospitals_tool
from tools.restaurants_tool import restaurants_tool
from tools.web_search_tool import web_search_tool


llm = Ollama(model="phi3", temperature=0)

tools = {
    "institutions": institutions_tool,
    "hospitals": hospitals_tool,
    "restaurants": restaurants_tool,
    "web": web_search_tool
}


def route_query(query: str):
    """
    Very simple rule-based routing (NO LangChain agent needed)
    """

    q = query.lower()

    # Institutions
    if any(x in q for x in ["university", "college", "school", "institution"]):

        if "how many" in q or "count" in q:
            sql = "SELECT COUNT(*) FROM institutions"
        else:
            sql = "SELECT * FROM institutions LIMIT 10"

        return tools["institutions"].func(sql)

    # Hospitals
    if any(x in q for x in ["hospital", "doctor", "bed"]):

        if "how many" in q or "count" in q:
            sql = "SELECT COUNT(*) FROM hospitals"
        else:
            sql = "SELECT * FROM hospitals LIMIT 10"

        return tools["hospitals"].func(sql)

    # Restaurants
    if any(x in q for x in ["restaurant", "food", "cafe"]):

        if "how many" in q or "count" in q:
            sql = "SELECT COUNT(*) FROM restaurants"
        else:
            sql = "SELECT * FROM restaurants LIMIT 10"

        return tools["restaurants"].func(sql)

    # Web Search
    return tools["web"].func(query)


def agent_executor(query: str):
    """
    Main entry function (used by main.py)
    """
    return route_query(query)


def format_response(result):
    return f"📊 Result:\n{result}"