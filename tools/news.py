import yfinance as yf

def get_stock_news(ticker: str):
    stock = yf.Ticker(ticker)
    news_items = stock.news or []

    results = []

    for item in news_items:
        title = (
            item.get("title")
            or item.get("content", {}).get("title")
            or "No title available"
        )

        source = (
            item.get("provider", {}).get("displayName")
            or " "
        )

        summary = (
            item.get("summary")
            or item.get("content", {}).get("summary")
            or item.get("description")
            or "No summary available"
        )

        results.append({
            "headline": title,
            "source": source,
            "summary": summary
        })

    return results