"""Fetches a remote price list with requests."""

import requests


def fetch_prices(url: str, session: requests.Session | None = None) -> dict[str, float]:
    http = session or requests.Session()
    response = http.get(url, timeout=5)
    response.raise_for_status()
    return {str(k): float(v) for k, v in response.json().items()}
