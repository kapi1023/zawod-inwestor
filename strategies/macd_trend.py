import pandas as pd
import numpy as np
from indicators.momentum import macd
from .base import BaseStrategy


class MACDTrendStrategy(BaseStrategy):
    def __init__(self, fast: int = 12, slow: int = 26, signal: int = 9):
        super().__init__(f"MACD_Trend_{fast}_{slow}_{signal}")
        self.fast = fast
        self.slow = slow
        self.signal_period = signal

    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()
        macd_df = macd(df["close"], self.fast, self.slow, self.signal_period)
        df = df.join(macd_df)
        df["signal"] = np.where(df["macd"] > df["signal"], 1, -1)
        return df
