import os
import matplotlib.pyplot as plt
import pandas as pd


def plot_equity(equity_curve: pd.DataFrame, title: str = "Equity Curve"):
    plt.figure(figsize=(10, 5))
    plt.plot(equity_curve.index, equity_curve["value"], label="Portfolio Value", linewidth=1.8)
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{title.replace(' ', '_')}.png")
    plt.close()


def plot_signals(data: pd.DataFrame, signals: pd.Series, title: str = "Buy/Sell Signals"):
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data["close"], label="Close", linewidth=1.5, color="black")

    buy_signals = data[signals == 1]
    sell_signals = data[signals == -1]

    plt.scatter(buy_signals.index, buy_signals["close"], marker="^", color="green", label="BUY", s=60)
    plt.scatter(sell_signals.index, sell_signals["close"], marker="v", color="red", label="SELL", s=60)

    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{title.replace(' ', '_')}.png")
    plt.close()

def plot_indicator(data: pd.DataFrame, columns: list, title: str):
    plt.figure(figsize=(10, 4))
    for c in columns:
        if c in data.columns:
            plt.plot(data.index, data[c], label=c, linewidth=1.2)
    plt.title(title)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{title.replace(' ', '_')}.png")
    plt.close()