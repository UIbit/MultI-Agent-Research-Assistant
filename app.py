import streamlit as st
from graph.workflow import app_graph
import io

st.set_page_config(page_title="Investment Research Assistant", page_icon="📈")

st.title("📈 Multi-Agent Investment Research Assistant")
st.markdown("""
Enter a company name or stock ticker below. Our multi-agent system will gather research, 
news, and financial data to generate a professional investment memo.
""")

company_input = st.text_input("Enter Company Name or Ticker (e.g., NVIDIA, AAPL, Tesla)", placeholder="e.g. Microsoft")

if st.button("Generate Investment Memo"):
    if not company_input:
        st.warning("Please enter a company name.")
    else:
        with st.spinner(f"Agents are hard at work researching {company_input}..."):
            try:
                # Initialize state
                initial_state = {
                    "company": company_input,
                    "ticker": None,
                    "research_summary": None,
                    "news_summary": None,
                    "financial_summary": None,
                    "investment_memo": None,
                    "error": None
                }
                
                # Run the graph
                final_state = app_graph.invoke(initial_state)
                
                if final_state.get('error'):
                    st.error(f"Error during analysis: {final_state['error']}")
                
                # Display Results
                st.success("Analysis Complete!")
                
                memo = final_state.get('investment_memo', "No memo generated.")
                st.markdown("---")
                st.markdown(memo)
                
                # Download Button
                st.download_button(
                    label="Download Memo as TXT",
                    data=memo,
                    file_name=f"{company_input}_Investment_Memo.txt",
                    mime="text/plain"
                )
                
                # Display individual agent outputs in tabs
                with st.expander("View Agent Raw Outputs"):
                    tab1, tab2, tab3 = st.tabs(["Research", "News", "Financials"])
                    with tab1:
                        st.write(final_state.get('research_summary'))
                    with tab2:
                        st.write(final_state.get('news_summary'))
                    with tab3:
                        st.write(final_state.get('financial_summary'))
                        
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")

st.sidebar.markdown("### Technologies Used")
st.sidebar.info("""
- **LangGraph**: Orchestration
- **Tavily**: Search API
- **yFinance**: Market Data
- **OpenAI**: Analysis & Synthesis
""")
