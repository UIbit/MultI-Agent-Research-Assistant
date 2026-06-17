from typing import TypedDict, Optional

class GraphState(TypedDict):
    """
    Represents the state of our multi-agent workflow.
    """
    company: str
    ticker: Optional[str]
    research_summary: Optional[str]
    news_summary: Optional[str]
    financial_summary: Optional[dict]
    investment_memo: Optional[str]
    error: Optional[str]
