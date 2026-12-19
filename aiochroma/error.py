"""ChromaLights error module."""

from __future__ import annotations

from typing import Any


class ChromaLightsError(Exception):
    """Base ChromaLights error."""

    def __init__(
        self, *args: Any, message: str | None = None, **_kwargs: Any
    ) -> None:
        """Initialise the error."""

        super().__init__(*args, message)


class ChromaLightsResultError(ChromaLightsError):
    """Chroma SDK returned a non-zero result."""


class ChromaLightsUnknownLayoutError(ChromaLightsError):
    """Unknown keyboard layout."""


class ChromaLightsUnknownTargetError(ChromaLightsError):
    """Unknown target device."""


class ChromaLightsWrongParameterError(ChromaLightsError):
    """Wrong parameter value."""
