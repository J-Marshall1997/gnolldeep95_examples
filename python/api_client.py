import requests
import time

class ApiClient:
    def __init__(self, base_url, api_key, min_interval_seconds=1.0):
        self.base_url = base_url.rstrip("/") + "/"  # normalize
        self.api_key = api_key
        self.min_interval_seconds = float(min_interval_seconds)
        self._last_request_ts = -1.0  # monotonic time of last request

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

    def test_api_health(self):
        response = self._get("health")
        assert response.status_code == 200, f"Health check failed: {response.status_code} {response.text}"

    def _get(self, path, *, params=None, headers=None):
        self._throttle()
        return self.session.get(f"{self.base_url}{path.lstrip('/')}", headers=headers, params=params)

    def _post(self, path, *, data=None, headers=None):
        self._throttle()
        return self.session.post(f"{self.base_url}{path.lstrip('/')}", headers=headers, json=data)