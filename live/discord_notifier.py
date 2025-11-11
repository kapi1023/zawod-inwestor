import requests

class DiscordNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send(self, message: str):
        if not self.webhook_url:
            print("[Discord] Brak adresu webhooka — pomiń wysyłanie.")
            return

        data = {"content": message}
        try:
            r = requests.post(self.webhook_url, json=data, timeout=5)
            if r.status_code >= 300:
                print(f"[Discord] Błąd HTTP {r.status_code}: {r.text[:100]}")
            else:
                print(f"[Discord] ✔ Wysłano: {message}")
        except Exception as e:
            print(f"[Discord] ❌ Wyjątek przy wysyłaniu: {e}")
