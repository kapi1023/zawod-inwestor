import sys
from data.loader import DataLoader
from backtest.engine import BacktestEngine
from visualization.chart import plot_equity
from config import CONFIG

# strategie
from strategies.ma_cross import MACrossStrategy
from strategies.rsi_reversal import RSIReversalStrategy
from strategies.macd_trend import MACDTrendStrategy


def select_strategy(name: str, params: dict):
    name = name.lower()
    if name == "ma_cross":
        return MACrossStrategy(**params)
    elif name == "rsi_reversal":
        return RSIReversalStrategy(**params)
    elif name == "macd_trend":
        return MACDTrendStrategy(**params)
    else:
        raise ValueError(f"Nieznana strategia: {name}")


def backtest_symbol(symbol: str, strategy_name: str, params: dict, cfg):
    loader = DataLoader()
    data = loader.load(symbol, interval=cfg["interval"], refresh=cfg["refresh_data"])
    strategy = select_strategy(strategy_name, params)
    bt = BacktestEngine(data, strategy, initial_cash=cfg["initial_cash"])
    result = bt.run()

    print(f"\n📈 {symbol.upper()} — {strategy.name}")
    for k, v in result["stats"].items():
        print(f"{k:15}: {v}")
    plot_equity(result["equity"], f"{symbol.upper()} - {strategy.name}")

    return result["stats"]


def main():
    print("=== GPW Trading Engine (multi-symbol, multi-strategy) ===")
    cfg = CONFIG
    all_stats = []

    # iteruj po każdej spółce i każdej strategii
    for symbol in cfg["symbols"]:
        for strat_name, strat_params in cfg["strategies"].items():
            try:
                stats = backtest_symbol(symbol, strat_name, strat_params, cfg)
                all_stats.append((symbol, strat_name, stats))
            except Exception as e:
                print(f"[{symbol} - {strat_name}] Błąd: {e}")

    # podsumowanie
    print("\n=== 🔍 Zbiorcze wyniki ===")
    for symbol, strat_name, s in all_stats:
        print(
            f"{symbol.upper():10} | {strat_name:12} → "
            f"CAGR: {s['CAGR']}% | Sharpe: {s['Sharpe']} | MDD: {s['Max Drawdown']}%"
        )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
