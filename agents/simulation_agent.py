import pandas as pd

def simulate_price_change(df: pd.DataFrame, percent_change: float) -> pd.DataFrame:
    df = df.copy()

    df.loc[df.index[-1], "close"] *= (1 + percent_change / 100)

    return df