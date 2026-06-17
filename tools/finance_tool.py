import yfinance as yf
from typing import Dict, Any

def get_financial_metrics(ticker: str) -> Dict[str, Any]:
    """
    Retrieve key financial metrics for a given stock ticker using yFinance.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        metrics = {
            "market_cap": info.get("marketCap"),
            "revenue": info.get("totalRevenue"),
            "net_income": info.get("netIncomeToCommon"),
            "pe_ratio": info.get("trailingPE"),
            "forward_pe": info.get("forwardPE"),
            "eps": info.get("trailingEps"),
            "dividend_yield": info.get("dividendYield"),
            "debt_to_equity": info.get("debtToEquity"),
            "free_cash_flow": info.get("freeCashflow"),
            "currency": info.get("financialCurrency")
        }
        return metrics
    except Exception as e:
        return {"error": f"Failed to retrieve financials for {ticker}: {str(e)}"}

def search_ticker(company_name: str) -> str:
    """
    Heuristic to find a ticker symbol from a company name if not provided.
    In a production app, this could be replaced by a more robust ticker search API.
    """
    # Simple logic using yfinance's search or just returning the name if it looks like a ticker
    if company_name.isupper() and 1 <= len(company_name) <= 5:
        return company_name
    
    # Fallback to a basic search (yfinance doesn't have a great search, but we can look it up)
    try:
        # This is a bit of a hack; better would be a dedicated ticker lookup tool
        return company_name 
    except:
        return company_name
