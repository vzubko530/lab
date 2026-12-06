"""Tests for the addition application."""

import pytest

from app import add


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
        (-2, -3, -5),
        (0, 7, 7),
        (10**12, 10**12, 2 * 10**12),
    ],
)
def test_add_integers(a, b, expected):
    assert add(a, b) == expected


def test_add_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_add_mixed_numbers():
    assert add(2, 0.5) == pytest.approx(2.5)
