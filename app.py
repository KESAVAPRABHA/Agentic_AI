import streamlit as st
import pandas as pd

from agent.stock_agent import run_agent
from tools.chart import generate_price_chart

st.set_page_config(page_title="Stock Insights AI Agent")

st.title("Stock Insights AI Agent")

ticker = st.text_input("Enter Stock Ticker (e.g., AAPL, TSLA)")
query = st.text_area("Ask your question")

if st.button("Get Insights"):
    if not ticker or not query:
        st.warning("Please enter both ticker and question.")
    else:
        result = run_agent(query, ticker)

        if isinstance(result, list) and result and "Metric" in result[0]:
            st.subheader("Stock Price Overview")
            df = pd.DataFrame(result)
            st.table(df)

        elif isinstance(result, dict):
            st.subheader("Company Fundamentals")

            for section, values in result.items():
                st.markdown(f"### {section.replace('_', ' ').title()}")

                section_df = pd.DataFrame(
                    list(values.items()),
                    columns=["Metric", "Value"]
                )
                st.table(section_df)

 
        elif isinstance(result, list):
            st.subheader("Latest News")

            for article in result:
                st.markdown(f"**{article['headline']}**")
                st.caption(article["source"])
                st.write(article["summary"])
                st.divider()

        else:
            st.write(result)

        st.subheader(" Price Trend")
        fig = generate_price_chart(ticker)
        st.pyplot(fig)