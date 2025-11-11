import pandas as pd
from .portfolio import Portfolio
from .metrics import summary


class BacktestEngine:
    def __init__(self, data: pd.DataFrame, strategy, initial_cash: float = 100000.0):
        self.data = data
        self.strategy = strategy
        self.initial_cash = initial_cash

    def run(self) -> dict:
        df = self.strategy.generate_signals(self.data)
        portfolio = Portfolio(self.initial_cash)
        for date, row in df.iterrows():
            portfolio.update(date, row["close"], row["signal"])
        equity = portfolio.get_equity_curve()
        stats = summary(equity)
        return {"equity": equity, "stats": stats}
