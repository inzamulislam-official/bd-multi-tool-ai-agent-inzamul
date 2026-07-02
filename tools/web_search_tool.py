from dotenv import load_dotenv

import os

from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

client = TavilyClient(api_key=api_key)

def web_search(query):
    response = client.search(query=query)
    return response

if __name__ == "__main__":
    result = web_search(
    "What is the healthcare policy of Bangladesh?"
)
    print(result)
    