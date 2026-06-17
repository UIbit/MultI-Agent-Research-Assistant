from graph.state import GraphState
from tools.tavily_tool import get_latest_news
from tools.llm import llm
from langchain_core.messages import HumanMessage, SystemMessage

def news_agent(state: GraphState) -> GraphState:
    """
    Agent responsible for retrieving and summarizing recent news and developments.
    """
    print(f"--- NEWS AGENT: Summarizing latest news for {state['company']} ---")
    
    # 1. Get news context
    raw_news = get_latest_news(state['company'])
    
    # 2. Use LLM to extract signals
    system_prompt = (
        "You are a market news analyst. Extract the most important developments for this "
        "company from the last few months. Categorize signals as POSITIVE or NEGATIVE. "
        "Identify key themes affecting the stock."
    )
    
    human_message = f"Analyze the following news context for {state['company']}:\n\n{raw_news}"
    
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_message)
    ])
    
    state['news_summary'] = response.content
    return state
