import pandas as pd
import os


def export_to_csv(insights: dict, strategy: str, scenario: str, ticker: str):
    data = {
        "ticker": ticker,
        "scenario": scenario,
        "trend": insights.get("trend"),
        "risk": insights.get("risk"),
        "latest_price": insights.get("latest_price"),
        "ma_10": insights.get("ma_10"),
        "ma_50": insights.get("ma_50"),
        "volatility": insights.get("volatility"),
        "daily_change_percent": insights.get("daily_change_percent"),
        "strategy": strategy
    }

    df = pd.DataFrame([data])

    file_path = "data/output.csv"

    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', header=False, index=False)
    else:
        df.to_csv(file_path, index=False)

    print(f"Exported: {scenario}")
    
    if scenario == "Base" and os.path.exists(file_path):
        os.remove(file_path)