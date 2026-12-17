Django Channels
===============

.. module:: django_orjson.channels

Extensions for using orjson with `Django Channels`__.

__ https://channels.readthedocs.io/

Install django-orjson with its ``channels`` extra:

.. code-block:: console

    $ python -m pip install 'django-orjson[channels]'

Use the provided consumers as drop-in replacements for Channels’ JSON WebSocket consumers:

.. code-block:: python

    from django_orjson.channels import AsyncJsonWebsocketConsumer


    class ChatConsumer(AsyncJsonWebsocketConsumer):
        async def receive_json(self, content):
            await self.send_json({"received": content})

.. autoclass:: JsonWebsocketConsumer

   A subclass of ``channels.generic.websocket.JsonWebsocketConsumer`` that encodes and decodes JSON with ``orjson``.
   Encoding uses :func:`django_orjson.default` to support additional Django types.

.. autoclass:: AsyncJsonWebsocketConsumer

   A subclass of ``channels.generic.websocket.AsyncJsonWebsocketConsumer`` that encodes and decodes JSON with ``orjson``.
   Encoding uses :func:`django_orjson.default` to support additional Django types.
