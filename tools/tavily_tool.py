import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

def get_tavily_client():
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in environment variables.")
    return TavilyClient(api_key=api_key)

def get_company_overview(company_name: str) -> str:
    """
    Search for a comprehensive overview of the company including business model and industry.
    """
    client = get_tavily_client()
    query = f"{company_name} company overview, business model, and industry analysis"
    search_result = client.search(query=query, search_depth="advanced", max_results=3)
    
    context = "\n".join([f"Source: {res['url']}\nContent: {res['content']}" for res in search_result['results']])
    return context

def get_latest_news(company_name: str) -> str:
    """
    Retrieve recent news articles and developments for the company.
    """
    client = get_tavily_client()
    query = f"latest news and developments for {company_name} in the last 6 months"
    search_result = client.search(query=query, search_depth="advanced", max_results=5)
    
    context = "\n".join([f"Source: {res['url']}\nContent: {res['content']}" for res in search_result['results']])
    return context
