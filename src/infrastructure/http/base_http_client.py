"""BaseHttpClient — a thin wrapper around httpx for outbound HTTP calls.

All external HTTP communication lives in infrastructure. Use this base
class as the foundation for service-specific clients (e.g., payment
gateway, notification service, etc.).
"""

from __future__ import annotations

from typing import Any

import httpx


class BaseHttpClient:
    """Async HTTP client backed by httpx."""

    def __init__(self, base_url: str, timeout: float = 10.0) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    async def get(self, path: str, **kwargs: Any) -> httpx.Response:
        async with httpx.AsyncClient(
            base_url=self._base_url, timeout=self._timeout
        ) as client:
            response = await client.get(path, **kwargs)
            response.raise_for_status()
            return response

    async def post(self, path: str, **kwargs: Any) -> httpx.Response:
        async with httpx.AsyncClient(
            base_url=self._base_url, timeout=self._timeout
        ) as client:
            response = await client.post(path, **kwargs)
            response.raise_for_status()
            return response
