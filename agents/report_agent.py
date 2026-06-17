from graph.state import GraphState
from tools.llm import llm
from prompts.report_prompt import REPORT_PROMPT
from langchain_core.messages import HumanMessage, SystemMessage

def report_agent(state: GraphState) -> GraphState:
    """
    Agent responsible for synthesizing all gathered data into a final investment memo.
    """
    print(f"--- REPORT AGENT: Generating final memo for {state['company']} ---")
    
    # Format the prompt with findings
    prompt_text = REPORT_PROMPT.format(
        company=state['company'],
        research_summary=state.get('research_summary', 'No research available.'),
        news_summary=state.get('news_summary', 'No news available.'),
        financial_summary=state.get('financial_summary', 'No financials available.')
    )
    
    response = llm.invoke([
        SystemMessage(content="You are a professional investment report writer."),
        HumanMessage(content=prompt_text)
    ])
    
    state['investment_memo'] = response.content
    return state
