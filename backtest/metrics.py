import pandas as pd
import numpy as np


def total_return(equity: pd.Series) -> float:
    return (equity.iloc[-1] / equity.iloc[0]) - 1


def cagr(equity: pd.Series) -> float:
    days = (equity.index[-1] - equity.index[0]).days
    return (equity.iloc[-1] / equity.iloc[0]) ** (365 / days) - 1


def sharpe_ratio(returns: pd.Series, risk_free_rate: float = 0.02) -> float:
    if returns.std() == 0:
        return 0.0
    excess = returns - (risk_free_rate / 252)
    return np.sqrt(252) * excess.mean() / excess.std()


def max_drawdown(equity: pd.Series) -> float:
    roll_max = equity.cummax()
    drawdown = (equity - roll_max) / roll_max
    return drawdown.min()


def summary(equity_curve: pd.DataFrame) -> dict:
    eq = equity_curve["value"]
    ret = equity_curve["returns"]
    return {
        "Total Return": round(total_return(eq) * 100, 2),
        "CAGR": round(cagr(eq) * 100, 2),
        "Sharpe": round(sharpe_ratio(ret), 2),
        "Max Drawdown": round(max_drawdown(eq) * 100, 2)
    }
