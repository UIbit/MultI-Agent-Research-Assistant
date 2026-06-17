from graph.state import GraphState
from tools.tavily_tool import get_company_overview
from tools.llm import llm
from langchain_core.messages import HumanMessage, SystemMessage

def research_agent(state: GraphState) -> GraphState:
    """
    Agent responsible for gathering company overview and business model information.
    """
    print(f"--- RESEARCH AGENT: Analyzing {state['company']} ---")
    
    # 1. Get raw search data
    raw_context = get_company_overview(state['company'])
    
    # 2. Use LLM to summarize and structure the research
    system_prompt = (
        "You are an expert equity research analyst. Your task is to provide a comprehensive "
        "overview of the company provided. Include business model, industry analysis, "
        "and primary value proposition. Be concise and professional."
    )
    
    human_message = f"Summarize the following research context for {state['company']}:\n\n{raw_context}"
    
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_message)
    ])
    
    state['research_summary'] = response.content
    return state
