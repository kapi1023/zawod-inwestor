import pandas as pd


def fill_missing_dates(df: pd.DataFrame) -> pd.DataFrame:
    df = df.asfreq("B")  # dni robocze
    df["close"].ffill(inplace=True)
    df["open"].fillna(df["close"], inplace=True)
    df["high"].fillna(df["close"], inplace=True)
    df["low"].fillna(df["close"], inplace=True)
    df["volume"].fillna(0, inplace=True)
    return df


def normalize(df: pd.DataFrame) -> pd.DataFrame:
    cols = ["open", "high", "low", "close"]
    for c in cols:
        df[c] = df[c].astype(float)
    return df


def resample(df: pd.DataFrame, interval: str = "W") -> pd.DataFrame:
    """
    Resampling: D (dziennie), W (tygodniowo), M (miesięcznie)
    """
    ohlc_dict = {
        "open": "first",
        "high": "max",
        "low": "min",
        "close": "last",
        "volume": "sum"
    }
    return df.resample(interval).apply(ohlc_dict).dropna()


if __name__ == "__main__":
    from loader import DataLoader
    loader = DataLoader()
    df = loader.load("pko.pl")
    df = fill_missing_dates(df)
    df = normalize(df)
    df_w = resample(df, "W")
    print(df_w.tail())
