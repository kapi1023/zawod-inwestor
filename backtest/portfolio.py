import pandas as pd


class Portfolio:
    def __init__(self, initial_cash: float = 100000.0):
        self.initial_cash = initial_cash
        self.cash = initial_cash
        self.position = 0
        self.history = []

    def update(self, date, price, signal):
        # sygnał 1 = kup, -1 = sprzedaj, 0 = nic
        if signal == 1 and self.position == 0:
            self.position = self.cash / price
            self.cash = 0
        elif signal == -1 and self.position > 0:
            self.cash = self.position * price
            self.position = 0
        value = self.cash + self.position * price
        self.history.append({"date": date, "value": value})

    def get_equity_curve(self) -> pd.DataFrame:
        df = pd.DataFrame(self.history)
        df.set_index("date", inplace=True)
        df["returns"] = df["value"].pct_change().fillna(0)
        return df
