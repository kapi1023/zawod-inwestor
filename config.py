CONFIG = {
    "symbols": [
        # WIG20 — największe spółki
        "cdr", "pko", "pkn", "pge", "peo", "ply", "dnp", "kgh", "ltp", "ale",
        "mbk", "cps", "lpp", "jsw", "pgn", "pzu", "tpe", "orn", "pkn", "ccc",
        
        # mWIG40 — średnie spółki
        "asb", "bnpp", "bud", "col", "crm", "dom", "eco", "ena", "eur", "gig",
        "get", "grl", "hst", "ing", "krx", "mlp", "nea", "pul", "rvu", "sie",
        "syn", "tpe", "ten", "trn", "vot", "wph", "xpl", "zel", "zal", "zon",
        # sWIG80 — mniejsze, często zmienne (dla testu strategii)
        "ago", "ats", "bmc", "bog", "cin", "crm", "cpg", "dvl", "elm", "fah",
        "hst", "ipo", "kty", "krm", "lbt", "mci", "mra", "mlc", "mst", "net",
        "nwg", "omn", "pra", "qqq", "rcs", "sel", "snk", "tln", "tpl", "unf",
        "vrg", "wit", "xtr", "zue", "zam", "zmt", "zpd"
    ], 
    "interval": "d",
    "strategies": {
        "ma_cross": {   # Przecięcie średnich
            "short_period": 20,
            "long_period": 100
        },
        "rsi_reversal": {  # RSI mean reversion
            "period": 14,
            "rsi_buy": 30,
            "rsi_sell": 70
        },
        "macd_trend": {  # MACD trend-following
            "fast": 12,
            "slow": 26,
            "signal": 9
        },
    },
    "initial_cash": 1_000.0,
    "refresh_data": False,
    "webhook": "https://discord.com/api/webhooks/1437891557356474401/MBS0c757tENmt46W1G4_x0CtXk4v_CMRGd8yaPpghQqyFfJ0Q4dqfqA6iHeGs5UYtzZl",
    "live_refresh_sec": 900,
    "min_agreement": 2
}