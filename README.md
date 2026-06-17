# Multi-Agent Investment Research Assistant

An AI-powered application that generates professional investment research memos for publicly traded companies using multiple specialized agents orchestrated through **LangGraph**.

## 🚀 Overview
Building a professional investment memo requires cross-referencing company business models, recent news developments, and hard financial metrics. This project automates that workflow using a multi-agent system.

### 🏗 Architecture
The system follows a sequential multi-agent workflow:
1.  **Research Agent**: Scours the web (via Tavily) for company description, business model, and industry status.
2.  **News Agent**: Aggregates recent news articles and classifies them into positive/negative signals.
3.  **Financial Agent**: Extracts real-time financial metrics (P/E, Revenue, Market Cap) using yFinance.
4.  **Report Agent**: Synthesizes all inputs into a structured markdown investment memo.

## 🛠 Tech Stack
-   **Python 3.11+**
-   **LangGraph**: For sophisticated agent orchestration and state management.
-   **LangChain**: To bridge LLMs with tools.
-   **Streamlit**: For a clean, interactive user interface.
-   **OpenAI (gpt-4o-mini)**: The brain behind the synthesis and analysis.
-   **Tavily Search**: Optimized search engine for LLMs.
-   **yFinance**: Reliable financial data provider.

## ⚙️ Installation

1.  **Clone the repository**:
    ```bash
    git clone <your-repo-url>
    cd investment-research-agent
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Environment Variables**:
    Create a `.env` file in the root directory:
    ```env
    OPENAI_API_KEY=your_openai_key
    TAVILY_API_KEY=your_tavily_key
    ```

## 🖥 Usage
Run the Streamlit application:
```bash
streamlit run app.py
```

## 🔮 Future Improvements
-   **Supervisor Agent**: Add a router to allow agents to backtrack or loop if data is missing.
-   **ChromaDB Integration**: Store and retrieve historical memos to provide comparative analysis.
-   **PDF Export**: Use `reportlab` to generate professional PDF documents instead of TXT downloads.
-   **SEC Filing Analysis**: Add a dedicated agent to parse 10-K and 10-Q filings.
