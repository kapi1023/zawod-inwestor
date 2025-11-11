# 📈 GPW Trader — Automated Multi-Strategy Bot

**GPW Trader** is an automated trading system for the Warsaw Stock Exchange (GPW).  
It combines multiple technical analysis strategies (MA Cross, RSI Reversal, MACD Trend)  
and generates **buy/sell signals** only when a majority of them agree.  
It supports both **backtesting** and **live monitoring** with **Discord notifications**.

---

## 🚀 Features
- 📊 Multi-strategy confirmation system (e.g. 2/3 must agree)
- 🧠 Strategies:
  - Moving Average Cross (trend)
  - RSI Reversal (mean reversion)
  - MACD Trend
- 💰 Portfolio management with cash balance and transaction history
- 🔔 Live signals via Discord webhook
- 🧵 Multi-threaded monitoring of multiple tickers
- 💾 Backtesting engine with equity curve visualization
- 🧩 Modular design — easy to add new indicators or strategies

---

## 🧱 Project Structure
/gpw_trader
│
├── data/
│ ├── loader.py
│ ├── preprocessing.py
│
├── indicators/
│ ├── moving_average.py
│ ├── momentum.py
│ ├── volatility.py
│
├── strategies/
│ ├── base.py
│ ├── ma_cross.py
│ ├── rsi_reversal.py
│ ├── macd_trend.py
│
├── backtest/
│ ├── portfolio.py
│ ├── metrics.py
│ ├── engine.py
│
├── live/
│ ├── monitor.py
│ ├── discord_notifier.py
│
├── visualization/
│ ├── chart.py
│
├── main.py
├── main_live.py
├── config_template.py # <-- copy this to config.py
└── requirements.txt

---

## ⚙️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/kapi1023/zawod-inwestor.git
cd gpw-trader
```
### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
###  4. Create your config
```bash
cp config_template.py config.py
```

Then edit `config.py` and set your own:
symbols list
Discord webhook URL
strategy parameters