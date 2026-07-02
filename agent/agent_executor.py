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

    if any(x in q for x in ["university", "college", "school", "institution"]):
        return tools["institutions"].func(f"SELECT * FROM institutions LIMIT 10")

    if any(x in q for x in ["hospital", "doctor", "bed"]):
        return tools["hospitals"].func(f"SELECT * FROM hospitals LIMIT 10")

    if any(x in q for x in ["restaurant", "food", "cafe"]):
        return tools["restaurants"].func(f"SELECT * FROM restaurants LIMIT 10")

    # fallback web search
    return tools["web"].func(query)


def agent_executor(query: str):
    """
    Main entry function (used by main.py)
    """
    return route_query(query)

def format_response(result):
    return f"📊 Result:\n{result}"