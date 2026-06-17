from langgraph.graph import StateGraph, END
from graph.state import GraphState
from agents.research_agent import research_agent
from agents.news_agent import news_agent
from agents.financial_agent import financial_agent
from agents.report_agent import report_agent

def create_workflow():
    """
    Create the LangGraph workflow defining agent transitions.
    """
    workflow = StateGraph(GraphState)

    # 1. Define Nodes
    workflow.add_node("research", research_agent)
    workflow.add_node("news", news_agent)
    workflow.add_node("financials", financial_agent)
    workflow.add_node("report", report_agent)

    # 2. Define Edges (Sequential path for this version)
    workflow.set_entry_point("research")
    workflow.add_edge("research", "news")
    workflow.add_edge("news", "financials")
    workflow.add_edge("financials", "report")
    workflow.add_edge("report", END)

    # 3. Compile the graph
    return workflow.compile()

# Instance to be used by the app
app_graph = create_workflow()
