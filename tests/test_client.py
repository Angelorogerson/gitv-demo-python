from typing import Any

import pytest
import requests

from demo_inventory.client import fetch_prices


class FakeResponse:
    def __init__(self, status: int, payload: dict[str, Any]) -> None:
        self.status_code = status
        self._payload = payload

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise requests.HTTPError(f"status {self.status_code}")

    def json(self) -> dict[str, Any]:
        return self._payload


class FakeSession:
    def __init__(self, response: FakeResponse) -> None:
        self.response = response
        self.calls: list[str] = []

    def get(self, url: str, timeout: int) -> FakeResponse:
        self.calls.append(url)
        return self.response


def test_fetch_prices_converts_values() -> None:
    session = FakeSession(FakeResponse(200, {"bolt": "0.10", "nut": 1}))
    assert fetch_prices("https://example.test/prices", session) == {"bolt": 0.1, "nut": 1.0}  # type: ignore[arg-type]
    assert session.calls == ["https://example.test/prices"]


def test_fetch_prices_raises_on_http_error() -> None:
    session = FakeSession(FakeResponse(500, {}))
    with pytest.raises(requests.HTTPError):
        fetch_prices("https://example.test/prices", session)  # type: ignore[arg-type]
