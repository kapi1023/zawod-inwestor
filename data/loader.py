import os
import pandas as pd
import requests
from io import StringIO


class DataLoader:
    BASE_URL = "https://stooq.pl/q/d/l/?s={symbol}&i={interval}"

    def __init__(self, cache_dir="data/cache"):
        self.cache_dir = cache_dir
        os.makedirs(self.cache_dir, exist_ok=True)

    def _cache_path(self, symbol: str, interval: str) -> str:
        return os.path.join(self.cache_dir, f"{symbol}_{interval}.csv")

    def _download_from_stooq(self, symbol: str, interval: str) -> pd.DataFrame:
        url = self.BASE_URL.format(symbol=symbol.lower(), interval=interval)
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200 or not resp.text.strip():
            raise ValueError(f"Nie udało się pobrać danych dla {symbol}")
        df = pd.read_csv(StringIO(resp.text))
        return df

    def _clean(self, df: pd.DataFrame) -> pd.DataFrame:
        rename_map = {
            "data": "date",
            "otwarcie": "open",
            "najwyzszy": "high",
            "najnizszy": "low",
            "zamkniecie": "close",
            "wolumen": "volume",
        }

        df.columns = [c.strip().lower() for c in df.columns]
        df.rename(columns=rename_map, inplace=True)

        if "date" not in df.columns:
            raise ValueError("Nie znaleziono kolumny 'Data' w danych")
        if "close" not in df.columns:
            raise ValueError("Nie znaleziono kolumny 'Zamkniecie' w danych")

        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])
        df = df.sort_values("date")
        df.set_index("date", inplace=True)
        df = df.dropna(subset=["close"])
        return df
    def load(self, symbol: str, interval: str = "d", refresh: bool = False) -> pd.DataFrame:
        """
        Pobiera dane akcji GPW ze Stooq.pl
        symbol: np. 'cdprojekt.pl', 'pko.pl', 'orlen.pl'
        interval: 'd' - dzienny, 'w' - tygodniowy, 'm' - miesięczny
        """
        path = self._cache_path(symbol, interval)

        if not refresh and os.path.exists(path):
            return pd.read_csv(path, parse_dates=["date"], index_col="date")
        df = self._download_from_stooq(symbol, interval)
        df = self._clean(df)
        df.to_csv(path)
        return df


if __name__ == "__main__":
    loader = DataLoader()
    data = loader.load("cdprojekt.pl", interval="d", refresh=True)
    print(data.tail())
