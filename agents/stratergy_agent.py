import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def clean_insights(insights: dict) -> dict:
    clean = {}
    for k, v in insights.items():
        if v is None:
            clean[k] = "N/A"
        else:
            clean[k] = v
    return clean


def generate_strategy(insights: dict, ticker: str) -> str:
    insights = clean_insights(insights)

    prompt = f"""
    You are an expert financial analyst.

    Analyze the following stock:

    Ticker: {ticker}

    Data:
    {insights}

    Provide:
    1. Clear Recommendation (Buy / Hold / Sell)
    2. Explanation based on trend, moving averages, and volatility
    3. Risk assessment
    4. Short-term outlook (1-2 lines)

    Keep it professional and structured.
    """

    print("Calling LLM...")

    response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

    return response.choices[0].message.content