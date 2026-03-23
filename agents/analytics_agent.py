import pandas as pd
import numpy as np


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["ma_10"] = df["close"].rolling(window=10).mean()
    df["ma_50"] = df["close"].rolling(window=50).mean()

    df["daily_return"] = df["close"].pct_change()

    df["volatility"] = df["daily_return"].rolling(window=10).std()

    return df


def detect_trend(df: pd.DataFrame) -> str:
    latest = df.iloc[-1]

    if latest["ma_10"] > latest["ma_50"]:
        return "Uptrend"
    elif latest["ma_10"] < latest["ma_50"]:
        return "Downtrend"
    else:
        return "Sideways"


def calculate_risk(df: pd.DataFrame) -> str:
    latest_vol = df["volatility"].iloc[-1]

    if pd.isna(latest_vol):
        return "Unknown"

    if latest_vol < 0.01:
        return "Low Risk"
    elif latest_vol < 0.02:
        return "Moderate Risk"
    else:
        return "High Risk"


def price_change(df):
    last = df["close"].iloc[-1]
    prev = df["close"].iloc[-2]

    return round(((last - prev) / prev) * 100, 2)


def generate_basic_insights(df: pd.DataFrame) -> dict:
    latest = df.iloc[-1]

    insights = {
        "trend": detect_trend(df),
        "risk": calculate_risk(df),
        "latest_price": float(latest["close"]),
        "ma_10": float(latest["ma_10"]) if not pd.isna(latest["ma_10"]) else None,
        "ma_50": float(latest["ma_50"]) if not pd.isna(latest["ma_50"]) else None,
        "volatility": float(latest["volatility"]) if not pd.isna(latest["volatility"]) else None,
        "daily_change_percent": float(price_change(df))
    }

    return insights