from __future__ import annotations

from typing import Any

import orjson
from channels.generic import websocket

from django_orjson import default


class JsonWebsocketConsumer(websocket.JsonWebsocketConsumer):
    """Synchronous JSON WebSocket consumer that uses orjson."""

    @classmethod
    def decode_json(cls, text_data: str) -> Any:
        return orjson.loads(text_data)

    @classmethod
    def encode_json(cls, content: Any) -> str:
        return orjson.dumps(content, default=default).decode()


class AsyncJsonWebsocketConsumer(websocket.AsyncJsonWebsocketConsumer):
    """Asynchronous JSON WebSocket consumer that uses orjson."""

    @classmethod
    async def decode_json(cls, text_data: str) -> Any:
        return orjson.loads(text_data)

    @classmethod
    async def encode_json(cls, content: Any) -> str:
        return orjson.dumps(content, default=default).decode()
