"""Testes das funções auxiliares da CLI (T-02)."""

from importlib.metadata import PackageNotFoundError
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

import yt_audio_dl
from yt_audio_dl.download import download_audio_from_url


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


@pytest.mark.parametrize("bad_url", ["", "   ", "\t"])
def test_download_audio_from_url_rejects_empty(bad_url: str, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="URL não pode ser vazio"):
        download_audio_from_url(bad_url, tmp_path)


def test_download_audio_from_url_strips_and_calls_best(tmp_path: Path) -> None:
    mock_best = MagicMock()
    with patch("yt_audio_dl.download.download_best_audio", mock_best):
        download_audio_from_url("  https://example.com/x  ", tmp_path)
    mock_best.assert_called_once_with("https://example.com/x", tmp_path)
