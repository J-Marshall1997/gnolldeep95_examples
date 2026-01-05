import time
import requests
import json
from dotenv import load_dotenv
import os


class ApplicationContext:
    def __init__(self, base_url, api_key, min_interval_seconds=1.0):
        self.base_url = base_url.rstrip("/") + "/"  # normalize
        self.api_key = api_key
        self.min_interval_seconds = float(min_interval_seconds)
        self._last_request_ts = 0.0  # monotonic time of last request

        # Optional: reuse connections (faster, less overhead)
        self.session = requests.Session()

    def _throttle(self):
        now = time.monotonic()
        elapsed = now - self._last_request_ts
        remaining = self.min_interval_seconds - elapsed
        if remaining > 0:
            time.sleep(remaining)
        # Set timestamp right before sending the request
        self._last_request_ts = time.monotonic()

    def _get(self, path, *, headers=None):
        self._throttle()
        return self.session.get(f"{self.base_url}{path.lstrip('/')}", headers=headers)

    def test_api_health(self):
        response = self._get("health")
        assert response.status_code == 200, f"Health check failed: {response.status_code} {response.text}"

    def get_characters(self):
        response = self._get(
            "api/characters",
            headers={"Authorization": f"ApiKey {self.api_key}"},
        )
        assert response.status_code == 200, f"Get characters failed: {response.status_code} {response.text}"

        characters = response.json()
        assert isinstance(characters, list)
        return characters if characters else None


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    base_url = os.getenv("BASE_URL")

    context = ApplicationContext(base_url, api_key)

    context.test_api_health()
    characters = context.get_characters()

    if characters:
        print(json.dumps(characters, indent=4))


if __name__ == "__main__":
    main()