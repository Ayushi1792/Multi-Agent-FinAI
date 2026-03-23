import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker: str, period="2y", interval="1d") -> pd.DataFrame:
    df = yf.download(ticker, period=period, interval=interval)

    if df.empty:
        raise ValueError("No data fetched. Check ticker symbol.")

    df.reset_index(inplace=True)
    return df

def preprocess_data(df):
    df = df.copy()

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [col[0] for col in df.columns]

    df.columns = [col.lower().replace(" ", "_") for col in df.columns]

    if "date" not in df.columns:
        df.reset_index(inplace=True)

    df = df.ffill()

    return df