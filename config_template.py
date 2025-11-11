CONFIG = {
    "symbols": ["cdr", "pko", "pkn"],  # add your tickers
    "interval": "d",

    "strategies": {
        "ma_cross": {
            "short_period": 20,
            "long_period": 100
        },
        "rsi_reversal": {
            "period": 14,
            "rsi_buy": 30,
            "rsi_sell": 70
        },
        "macd_trend": {
            "fast": 12,
            "slow": 26,
            "signal": 9
        },
    },

    "min_agreement": 2,
    "initial_cash": 1_000.0,
    "refresh_data": False,

    "webhook": "YOUR_DISCORD_WEBHOOK_URL_HERE",

    "live_refresh_sec": 900
}
