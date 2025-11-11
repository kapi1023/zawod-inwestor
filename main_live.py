from config import CONFIG
from live.monitor import LiveMonitor

if __name__ == "__main__":
    print("=== GPW Trader — Tryb LIVE (Multi-strategy confirm) ===")

    cfg = CONFIG

    monitor = LiveMonitor(
        symbols=cfg["symbols"],
        interval=cfg["interval"],
        strategy_params=cfg["strategies"], 
        webhook_url=cfg["webhook"],
        refresh_sec=cfg["live_refresh_sec"],
        min_agreement=cfg["min_agreement"] 
    )

    monitor.run()
