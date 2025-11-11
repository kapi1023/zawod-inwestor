import requests

class DiscordNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send(self, message: str):
        data = {"content": message}
        try:
            r = requests.post(self.webhook_url, json=data, timeout=5)
            if r.status_code >= 300:
                print(f"[Discord] Błąd HTTP {r.status_code}")
        except Exception as e:
            print(f"[Discord] Wyjątek: {e}")
