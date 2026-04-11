**<h2>Multi-Agent Financial AI System</h2>**

An AI-powered system that analyzes stock market data, generates insights, and recommends investment strategies using a multi-agent architecture and Large Language Models (LLMs).

**<h3>Overview</h3>**

This project automates the financial analysis pipeline by combining data processing, analytics, simulation, and AI reasoning into a single workflow.

It:

1. Fetches real-time stock data
2. Performs feature engineering (moving averages, volatility, returns)
3. Identifies trends and risk levels
4. Simulates different market scenarios
5. Generates human-readable investment strategies

**<h3>Architecture</h3>**

The system is divided into specialized agents:

1. Data Agent → Fetches and preprocesses stock data
2. Analytics Agent → Computes indicators (MA10, MA50, volatility, returns)
3. Simulation Agent → Creates market scenarios (Bullish, Bearish, Base)
4. Strategy Agent → Uses LLM to generate actionable insights
5. Exporter Module → Saves outputs for further analysis

**<h3>Features</h3>**

📊 Processes ~500+ data points per run

📈 Generates 10+ financial features

🔁 Scenario-based analysis (3 market conditions)

🤖 AI-generated strategy recommendations

📁 CSV export for future dashboard integration

**<h3>Tech Stack</h3>**
Python
Pandas, NumPy
yFinance API
Scikit-learn
Matplotlib
OpenAI / Groq (LLM)
python-dotenv

**<h3>Project Structure</h3>**

~~~
Multi-Agent-FinAI/
│
├── agents/
│   ├── data_agent.py
│   ├── analytics_agent.py
│   ├── strategy_agent.py
│   ├── simulation_agent.py
│
├── utils/
│   ├── exporter.py
│
├── data/
│   ├── output.csv
│
├── visualise.py
├── main.py
├── requirements.txt
~~~

**<h3>Getting Started</h3>**

1. Clone the repository

~~~
git clone https://github.com/YOUR_USERNAME/Multi-Agent-FinAI.git
cd Multi-Agent-FinAI
~~~

2. Create virtual environment
~~~
python3 -m venv venv
source venv/bin/activate
~~~

3. Install dependencies
~~~
pip install -r requirements.txt
~~~

5. Run the project
~~~
python main.py
~~~

**<h4>Output</h4>**
- Console:
Trend, risk, volatility insights
AI-generated strategies
- File:
~~~
data/output.csv
~~~
Example Insight

Trend: Downtrend

Risk: Moderate

Strategy: Sell

Scenario Analysis:

Bullish → Improved outlook

Bearish → High risk, stronger sell signal

**<h4>Future Improvements</h4>**
- Interactive dashboard (React / Streamlit)
- Real-time API integration
- Multi-stock portfolio analysis
- Advanced multi-agent workflows

👩‍💻 Author

Ayushi Ojha

AI/ML Enthusiast
