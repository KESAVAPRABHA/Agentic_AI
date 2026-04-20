from services.llm import get_llm
from tools.stock_price import get_stock_price
from tools.fundamentals import get_fundamentals
from tools.news import get_stock_news
from agent.prompt import SYSTEM_PROMPT
llm = get_llm()

def run_agent(query: str, ticker: str):
    prompt = f"""
{SYSTEM_PROMPT}

User question: {query}
"""

    decision = llm.generate_content(prompt).text.strip().upper()

    if "PRICE" in decision:
        return get_stock_price(ticker)

    if "FUNDAMENTALS" in decision:
        return get_fundamentals(ticker)

    if "NEWS" in decision:
        return get_stock_news(ticker)

    return "Sorry, I could not understand the request."