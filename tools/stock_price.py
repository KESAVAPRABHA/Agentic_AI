from services.yfinance_client import get_stock
import pandas as pd

def get_stock_price(ticker: str):
    stock = get_stock(ticker)
    data = stock.history(period="2d")

    if data.empty:
        return []

    table_data = [
        {
            "Metric": "Current Price",
            "Value": round(data["Close"].iloc[-1], 2)
        },
        {
            "Metric": "Previous Close",
            "Value": round(data["Close"].iloc[-2], 2)
        },
        {
            "Metric": "Open",
            "Value": round(data["Open"].iloc[-1], 2)
        },
        {
            "Metric": "Day High",
            "Value": round(data["High"].iloc[-1], 2)
        },
        {
            "Metric": "Day Low",
            "Value": round(data["Low"].iloc[-1], 2)
        },
        {
            "Metric": "Volume",
            "Value": int(data["Volume"].iloc[-1])
        }
    ]

    return table_data
