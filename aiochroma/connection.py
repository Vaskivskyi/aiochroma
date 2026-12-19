"""ChromaLights connection module."""

from __future__ import annotations

import asyncio
from collections.abc import Callable
import json
import logging
from typing import Any

import aiohttp

from aiochroma.const import (
    CREDENTIALS,
    DEFAULT_PORT,
    DEFAULT_SLEEP,
    HEADERS,
    URL_MAIN,
)
from aiochroma.error import ChromaLightsError, ChromaLightsResultError

_LOGGER = logging.getLogger(__name__)

_HTTP_NOT_FOUND = 404


class Connection:
    """Chroma SDK connection."""

    def __init__(
        self,
        host: str,
        port: int = DEFAULT_PORT,
        session: aiohttp.ClientSession | None = None,
    ) -> None:
        """Initialise the connection."""

        self._host = host
        self._port = port
        self._session: aiohttp.ClientSession = (
            session if session else aiohttp.ClientSession()
        )

        self._identity: dict[str, Any] = {}
        self._connected: bool = False
        self._sid: int | None = None

    ### ------------------------
    ### Service methods -->
    ### ------------------------

    def _mark_disconnected(self) -> None:
        """Mark connection as disconnected."""

        self._connected = False

    ### ------------------------
    ### <-- Service methods
    ### ------------------------

    ### SEND REQUESTS ->

    async def async_request(
        self,
        endpoint: str,
        method: Callable[..., Any],
        payload: str = "",
        interval: float = DEFAULT_SLEEP,
    ) -> dict[str, Any]:
        """Send a request."""

        # Check that we are connected
        if (
            not self._connected
            and endpoint != URL_MAIN
            and not await self.async_connect()
        ):
            raise ChromaLightsError("Cannot connect to Chroma SDK")

        if self._sid is None:
            url = f"http://{self._host}:{self._port}/{endpoint}"
        else:
            url = f"http://{self._host}:{self._sid}/chromasdk/{endpoint}"

        try:
            async with method(
                url=url, headers=HEADERS, data=payload, ssl=False
            ) as response:
                if response.status == _HTTP_NOT_FOUND:
                    raise ChromaLightsError("Chroma SDK is not available")

                # Debug: Get raw response text first
                raw_text = await response.text()
                _LOGGER.debug("Raw response for %s: %s", endpoint, raw_text)

                try:
                    json_body = json.loads(raw_text)
                except (json.JSONDecodeError, ValueError) as json_ex:
                    _LOGGER.error(
                        "Failed to parse JSON response for %s: %s",
                        endpoint,
                        raw_text,
                    )
                    raise ChromaLightsError(
                        f"Invalid JSON response from Chroma SDK: {raw_text}"
                    ) from json_ex

                # Check if result is a dict before trying to access it
                if not isinstance(json_body, dict):
                    _LOGGER.error(
                        "Response for %s is not a dict: %s",
                        endpoint,
                        json_body,
                    )
                    raise ChromaLightsError(
                        f"Invalid response type: {type(json_body)}"
                    )

                if "result" in json_body and json_body["result"] != 0:
                    raise ChromaLightsResultError(json_body["result"])

                await self.async_sleep(interval)

                return json_body

        except aiohttp.ClientConnectorError as ex:
            self._mark_disconnected()
            raise ChromaLightsError("Cannot connect to the Chroma SDK") from ex

        except Exception as ex:
            self._mark_disconnected()
            raise ChromaLightsError(
                "Error communicating with the Chroma SDK"
            ) from ex

    async def async_delete(
        self,
        endpoint: str = "",
        payload: str = "",
        interval: float = DEFAULT_SLEEP,
    ) -> dict[str, Any]:
        """Send DELETE request."""

        return await self.async_request(
            endpoint, self._session.delete, payload, interval
        )

    async def async_get(
        self,
        endpoint: str,
        payload: str = "",
        interval: float = DEFAULT_SLEEP,
    ) -> dict[str, Any]:
        """Send GET request."""

        return await self.async_request(
            endpoint, self._session.get, payload, interval
        )

    async def async_post(
        self,
        endpoint: str,
        payload: str = "",
        interval: float = DEFAULT_SLEEP,
    ) -> dict[str, Any]:
        """Send POST request."""

        return await self.async_request(
            endpoint, self._session.post, payload, interval
        )

    async def async_put(
        self,
        endpoint: str,
        payload: str = "",
        interval: float = DEFAULT_SLEEP,
    ) -> dict[str, Any]:
        """Send PUT request."""

        return await self.async_request(
            endpoint, self._session.put, payload, interval
        )

    ### <- SEND REQUESTS

    async def async_sleep(self, interval: float = DEFAULT_SLEEP) -> None:
        """Wait for the interval."""

        await asyncio.sleep(interval)

    async def async_identify(self) -> None:
        """Identify the Chroma SDK."""

        if not self._identity and not self._connected:
            result = await self.async_get(URL_MAIN)
            if "version" in result:
                self._identity = result
                _LOGGER.debug("Identity collected: %s", self._identity)
            else:
                _LOGGER.warning("Cannot collect identity: %s", result)

    async def async_connect(self) -> bool:
        """Connect to the Chroma SDK."""

        result = await self.async_post(URL_MAIN, CREDENTIALS)
        if "sessionid" in result:
            self._sid = int(result["sessionid"])
            self._connected = True
            return True
        return False

    async def async_disconnect(self) -> None:
        """Disconnect from the Chroma SDK."""

        await self.async_delete()

    async def async_keep(self) -> int:
        """Keep the connection active."""

        result = await self.async_put("heartbeat")

        # Debug: Log the actual result to see what we're getting
        _LOGGER.debug("Heartbeat result: %s", result)

        if "tick" not in result:
            _LOGGER.error("No 'tick' key in heartbeat response: %s", result)
            raise ChromaLightsError(
                "Invalid heartbeat response - missing 'tick' field"
            )
        return int(result["tick"])

    @property
    def connected(self) -> bool:
        """Return the connection state."""

        return self._connected

    @property
    def sid(self) -> int | None:
        """Return the session ID."""

        return self._sid

    @property
    def identity(self) -> dict[str, Any]:
        """Return the Chroma SDK identity."""

        return self._identity
