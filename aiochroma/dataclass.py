"""ChromaLights dataclass module."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CLColor:
    """RGB color."""

    r: int = 0
    g: int = 0
    b: int = 0

    def as_int(self) -> int:
        """Return the color as a single BGR integer."""

        return self.r + self.g * 256 + self.b * 65536

    def brightness(self) -> int:
        """Return the maximum single-channel value."""

        return max(self.r, self.g, self.b)

    def scale(self, scale: float) -> CLColor:
        """Return the color scaled by a ratio or a 0-255 brightness."""

        if isinstance(scale, int):
            return self.scale(scale / 255)
        return CLColor(
            round(self.r * scale),
            round(self.g * scale),
            round(self.b * scale),
        )


@dataclass
class CLKey:
    """Keyboard key position."""

    row: int
    column: int
