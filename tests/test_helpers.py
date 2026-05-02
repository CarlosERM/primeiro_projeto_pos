"""Testes das funções auxiliares da CLI (T-02)."""

from importlib.metadata import PackageNotFoundError
from unittest.mock import patch

import pytest

import yt_audio_dl


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("ERROR: something failed", "something failed"),
        ("error: lowercase", "lowercase"),
        ("  ERROR: spaced  ", "spaced"),
        ("no prefix here", "no prefix here"),
        ("  plain  ", "plain"),
    ],
)
def test_normalize_error_detail(raw: str, expected: str) -> None:
    assert yt_audio_dl._normalize_error_detail(raw) == expected


def test_package_version_from_metadata() -> None:
    with patch.object(yt_audio_dl, "version", return_value="9.8.7"):
        assert yt_audio_dl._package_version() == "9.8.7"


def test_package_version_fallback_when_not_installed() -> None:
    with patch.object(yt_audio_dl, "version", side_effect=PackageNotFoundError()):
        assert yt_audio_dl._package_version() == "0.0.0+unknown"
