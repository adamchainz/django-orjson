from __future__ import annotations

import uuid

from asgiref.sync import async_to_sync

from django_orjson.channels import AsyncJsonWebsocketConsumer, JsonWebsocketConsumer


class TestJsonWebsocketConsumer:
    def test_decode_json(self) -> None:
        result = JsonWebsocketConsumer.decode_json('{"key":"value"}')
        assert result == {"key": "value"}

    def test_encode_json(self) -> None:
        result = JsonWebsocketConsumer.encode_json({"key": "value"})
        assert result == '{"key":"value"}'

    def test_encode_json_uses_django_default(self) -> None:
        value = uuid.UUID("12345678-1234-5678-1234-567812345678")
        result = JsonWebsocketConsumer.encode_json({"id": value})
        assert result == '{"id":"12345678-1234-5678-1234-567812345678"}'


class TestAsyncJsonWebsocketConsumer:
    def test_decode_json(self) -> None:
        result = async_to_sync(AsyncJsonWebsocketConsumer.decode_json)(
            '{"key":"value"}'
        )
        assert result == {"key": "value"}

    def test_encode_json(self) -> None:
        result = async_to_sync(AsyncJsonWebsocketConsumer.encode_json)({"key": "value"})
        assert result == '{"key":"value"}'

    def test_encode_json_uses_django_default(self) -> None:
        value = uuid.UUID("12345678-1234-5678-1234-567812345678")
        result = async_to_sync(AsyncJsonWebsocketConsumer.encode_json)({"id": value})
        assert result == '{"id":"12345678-1234-5678-1234-567812345678"}'
