import pandas as pd
import numpy as np
from indicators.moving_average import sma
from .base import BaseStrategy


class MACrossStrategy(BaseStrategy):
    def __init__(self, short_period: int = 20, long_period: int = 100):
        super().__init__(f"MA_Cross_{short_period}_{long_period}")
        self.short_period = short_period
        self.long_period = long_period

    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()
        df["sma_short"] = sma(df["close"], self.short_period)
        df["sma_long"] = sma(df["close"], self.long_period)
        df["signal"] = np.where(df["sma_short"] > df["sma_long"], 1, -1)
        return df
