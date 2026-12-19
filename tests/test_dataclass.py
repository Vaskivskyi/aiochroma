"""Tests for the dataclass module."""

from __future__ import annotations

import pytest

from aiochroma.dataclass import CLColor


def test_as_int() -> None:
    """Test the BGR integer of a color."""

    assert CLColor(1, 2, 3).as_int() == 1 + 2 * 256 + 3 * 65536


def test_brightness() -> None:
    """Test the maximum channel value."""

    assert CLColor(10, 200, 30).brightness() == 200


@pytest.mark.parametrize(
    ("scale", "expected"),
    [
        (0.5, CLColor(50, 100, 25)),
        (255, CLColor(100, 200, 50)),
        (0, CLColor(0, 0, 0)),
    ],
)
def test_scale(scale: float, expected: CLColor) -> None:
    """Test scaling by a ratio or a 0-255 brightness."""

    assert CLColor(100, 200, 50).scale(scale) == expected
