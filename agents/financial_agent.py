from graph.state import GraphState
from tools.finance_tool import get_financial_metrics, search_ticker

def financial_agent(state: GraphState) -> GraphState:
    """
    Agent responsible for retrieving key financial metrics using yFinance.
    """
    company = state['company']
    print(f"--- FINANCIAL AGENT: Gathering metrics for {company} ---")
    
    # 1. Determine Ticker
    # If the user input is a ticker (like TSLA), use it; otherwise, this usually needs a lookup.
    ticker = search_ticker(company)
    state['ticker'] = ticker
    
    # 2. Get metrics
    metrics = get_financial_metrics(ticker)
    
    if "error" in metrics:
        state['error'] = metrics["error"]
        state['financial_summary'] = {}
    else:
        state['financial_summary'] = metrics
        
    return state
