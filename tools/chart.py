import matplotlib.pyplot as plt
import yfinance as yf

def generate_price_chart(ticker: str):
    data = yf.download(ticker, period="6mo")

    fig, ax = plt.subplots()
    ax.plot(data.index, data["Close"], label="Close Price")
    ax.set_title(f"{ticker} Price Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Close Price")
    ax.legend()

    return fig