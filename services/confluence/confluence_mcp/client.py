import base64
from typing import Any

import httpx

from .config import ConfluenceSettings


def _basic_auth_header(email: str, token: str) -> str:
    encoded = base64.b64encode(f"{email}:{token}".encode()).decode()
    return f"Basic {encoded}"


class ConfluenceClient:
    """Uses v2 API for CRUD, v1 for CQL search (v2 has no search endpoint yet)."""

    def __init__(self, config: ConfluenceSettings):
        headers = {
            "Authorization": _basic_auth_header(config.confluence_email, config.confluence_api_token),
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        self._v2 = httpx.AsyncClient(
            base_url=f"{config.confluence_url}/wiki/api/v2",
            headers=headers,
            timeout=30.0,
        )
        self._v1 = httpx.AsyncClient(
            base_url=f"{config.confluence_url}/wiki/rest/api",
            headers=headers,
            timeout=30.0,
        )

    async def _send_v2(self, method: str, path: str, **kwargs: Any) -> Any:
        r = await self._v2.request(method, path, **kwargs)
        r.raise_for_status()
        return r.json() if r.content else None

    async def _send_v1(self, method: str, path: str, **kwargs: Any) -> Any:
        r = await self._v1.request(method, path, **kwargs)
        r.raise_for_status()
        return r.json() if r.content else None

    async def get_page(self, page_id: str) -> dict:
        return await self._send_v2("GET", f"/pages/{page_id}", params={"body-format": "storage"})

    async def create_page(
        self, space_id: str, title: str, content: str, parent_id: str | None = None
    ) -> dict:
        payload: dict = {
            "spaceId": space_id,
            "status": "current",
            "title": title,
            "body": {"representation": "storage", "value": content},
        }
        if parent_id:
            payload["parentId"] = parent_id
        return await self._send_v2("POST", "/pages", json=payload)

    async def update_page(self, page_id: str, title: str, content: str, version: int) -> dict:
        return await self._send_v2(
            "PUT",
            f"/pages/{page_id}",
            json={
                "id": page_id,
                "status": "current",
                "title": title,
                "body": {"representation": "storage", "value": content},
                "version": {"number": version},
            },
        )

    async def list_spaces(self, limit: int = 50) -> dict:
        return await self._send_v2("GET", "/spaces", params={"limit": limit})

    async def get_space_pages(self, space_id: str, limit: int = 50) -> dict:
        return await self._send_v2("GET", f"/spaces/{space_id}/pages", params={"limit": limit})

    async def search(self, cql: str, limit: int = 25) -> dict:
        return await self._send_v1("GET", "/content/search", params={"cql": cql, "limit": limit})

    async def close(self) -> None:
        await self._v2.aclose()
        await self._v1.aclose()
