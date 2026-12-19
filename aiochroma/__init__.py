"""ChromaLights library."""

from __future__ import annotations

from .aiochroma import ChromaLights
from .connection import Connection
from .dataclass import CLColor, CLKey
from .error import (
    ChromaLightsError,
    ChromaLightsResultError,
    ChromaLightsUnknownLayoutError,
    ChromaLightsUnknownTargetError,
    ChromaLightsWrongParameterError,
)

__all__ = [
    "CLColor",
    "CLKey",
    "ChromaLights",
    "ChromaLightsError",
    "ChromaLightsResultError",
    "ChromaLightsUnknownLayoutError",
    "ChromaLightsUnknownTargetError",
    "ChromaLightsWrongParameterError",
    "Connection",
]
