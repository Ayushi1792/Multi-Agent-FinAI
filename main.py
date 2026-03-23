from agents.data_agent import fetch_stock_data, preprocess_data
from agents.analytics_agent import add_features, generate_basic_insights
from agents.stratergy_agent import generate_strategy  
from agents.simulation_agent import simulate_price_change
from visualise import plot_stock
from utils.exporter import export_to_csv


if __name__ == "__main__":
    ticker = "AAPL"

    df = fetch_stock_data(ticker)
    df = preprocess_data(df)
    df = add_features(df)

    print(df.tail())

    plot_stock(df, ticker)

    insights = generate_basic_insights(df)
    print("\n=== Base Insights ===")
    print(insights)

    strategy = generate_strategy(insights, ticker)
    print("\n=== Base Strategy ===")
    print(strategy)

    export_to_csv(insights, strategy, "Base", ticker)

    scenarios = {
        "Bullish (+5%)": 5,
        "Neutral (0%)": 0,
        "Bearish (-10%)": -10
    }

    for name, change in scenarios.items():
        print(f"\n=== Scenario: {name} ===")

        sim_df = simulate_price_change(df, change)
        sim_df = add_features(sim_df)

        sim_insights = generate_basic_insights(sim_df)
        print("\nInsights:")
        print(sim_insights)

        sim_strategy = generate_strategy(sim_insights, ticker)
        print("\nStrategy:")
        print(sim_strategy)

        export_to_csv(sim_insights, sim_strategy, name, ticker)