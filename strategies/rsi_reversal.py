import pandas as pd
import numpy as np
from indicators.momentum import rsi
from .base import BaseStrategy


class RSIReversalStrategy(BaseStrategy):
    def __init__(self, period: int = 14, rsi_buy: float = 30, rsi_sell: float = 70):
        super().__init__(f"RSI_Reversal_{period}_{rsi_buy}_{rsi_sell}")
        self.period = period
        self.rsi_buy = rsi_buy
        self.rsi_sell = rsi_sell

    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()
        df["rsi"] = rsi(df["close"], self.period)

        # logika mean-reversion: kup, gdy RSI < 30, sprzedaj, gdy RSI > 70
        df["signal"] = np.where(df["rsi"] < self.rsi_buy, 1,
                        np.where(df["rsi"] > self.rsi_sell, -1, 0))
        return df
