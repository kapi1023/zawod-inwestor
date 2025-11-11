import time
import threading
from data.loader import DataLoader
from live.discord_notifier import DiscordNotifier

from strategies.ma_cross import MACrossStrategy
from strategies.rsi_reversal import RSIReversalStrategy
from strategies.macd_trend import MACDTrendStrategy


class LiveMonitor:
    def __init__(self, symbols, interval, strategy_params, webhook_url, refresh_sec=900, min_agreement=2):
        self.symbols = symbols
        self.interval = interval
        self.strategy_params = strategy_params
        self.webhook_url = webhook_url
        self.refresh_sec = refresh_sec
        self.min_agreement = min_agreement
        self.last_signals = {s: 0 for s in symbols}
        self.notifier = DiscordNotifier(webhook_url)
        self.loader = DataLoader()

        self.strategies = [
            ("MA_Cross", MACrossStrategy(**strategy_params["ma_cross"])),
            ("RSI_Reversal", RSIReversalStrategy(**strategy_params["rsi_reversal"])),
            ("MACD_Trend", MACDTrendStrategy(**strategy_params["macd_trend"])),
        ]

    def monitor_symbol(self, symbol):
        print(f"▶️ Start monitorowania {symbol.upper()} (3-strategy confirm mode, min={self.min_agreement})")

        while True:
            try:
                df = self.loader.load(symbol, interval=self.interval, refresh=True)

                signals = []
                signal_map = {}  # strategia -> sygnał tekstowy

                for name, strategy in self.strategies:
                    df_s = strategy.generate_signals(df.copy())
                    sig = int(df_s["signal"].iloc[-1])
                    signals.append(sig)
                    if sig == 1:
                        signal_map[name] = "🟢 KUPNO"
                    elif sig == -1:
                        signal_map[name] = "🔴 SPRZEDAŻ"
                    else:
                        signal_map[name] = "⚪ BRAK"

                buy_count = signals.count(1)
                sell_count = signals.count(-1)

                if buy_count >= self.min_agreement:
                    signal = 1
                elif sell_count >= self.min_agreement:
                    signal = -1
                else:
                    signal = 0

                price = float(df["close"].iloc[-1])

                # 💬 Wypisanie stanu strategii w konsoli
                print(f"\n[{symbol.upper()}] Cena: {price:.2f}")
                for n, s in signal_map.items():
                    print(f"  - {n}: {s}")

                if signal != self.last_signals[symbol]:
                    self.last_signals[symbol] = signal

                    # 🟢 KUPNO
                    if signal == 1:
                        msg = (
                            f"🟢 **SYGNAŁ KUPNA ({buy_count}/{len(self.strategies)})** — {symbol.upper()}\n"
                            f"💰 Cena: `{price:.2f}`\n"
                            f"📊 Strategie:\n"
                            + "\n".join([f"- {n}: {s}" for n, s in signal_map.items()])
                        )

                    # 🔴 SPRZEDAŻ
                    elif signal == -1:
                        msg = (
                            f"🔴 **SYGNAŁ SPRZEDAŻY ({sell_count}/{len(self.strategies)})** — {symbol.upper()}\n"
                            f"💰 Cena: `{price:.2f}`\n"
                            f"📊 Strategie:\n"
                            + "\n".join([f"- {n}: {s}" for n, s in signal_map.items()])
                        )

                    # ⚪ BRAK ZGODNOŚCI
                    else:
                        msg = (
                            f"⚪ Brak zgodności strategii — {symbol.upper()}\n"
                            f"📊 Strategie:\n"
                            + "\n".join([f"- {n}: {s}" for n, s in signal_map.items()])
                        )

                    self.notifier.send(msg)

                time.sleep(self.refresh_sec)

            except Exception as e:
                print(f"[{symbol}] Błąd: {e}")
                time.sleep(self.refresh_sec)

    def run(self):
        threads = []
        semaphore = threading.Semaphore(10) 

        def limited_monitor(symbol):
            with semaphore:
                self.monitor_symbol(symbol)

        for s in self.symbols:
            t = threading.Thread(target=limited_monitor, args=(s,))
            t.start()
            threads.append(t)
        for t in threads:
            t.join()

