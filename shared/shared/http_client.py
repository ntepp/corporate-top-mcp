from typing import Any

import httpx


class BaseHTTPClient:
    def __init__(self, base_url: str, headers: dict[str, str], timeout: float = 30.0):
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
        )

    async def _send(self, method: str, path: str, **kwargs: Any) -> Any:
        response = await self._client.request(method, path, **kwargs)
        response.raise_for_status()
        return response.json() if response.content else None

    async def get(self, path: str, **kwargs: Any) -> Any:
        return await self._send("GET", path, **kwargs)

    async def post(self, path: str, **kwargs: Any) -> Any:
        return await self._send("POST", path, **kwargs)

    async def put(self, path: str, **kwargs: Any) -> Any:
        return await self._send("PUT", path, **kwargs)

    async def delete(self, path: str, **kwargs: Any) -> Any:
        return await self._send("DELETE", path, **kwargs)

    async def close(self) -> None:
        await self._client.aclose()
