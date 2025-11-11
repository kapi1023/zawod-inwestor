import pandas as pd
from abc import ABC, abstractmethod


class BaseStrategy(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Implementacja powinna zwracać DataFrame z kolumną 'signal'
        (1 = kupno, -1 = sprzedaż, 0 = brak pozycji)
        """
        pass
