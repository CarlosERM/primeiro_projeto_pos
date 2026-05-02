"""Testes de ``download_best_audio`` com ``YoutubeDL`` mockado (T-04)."""

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from yt_dlp.utils import DownloadError

from yt_audio_dl.download import download_best_audio


def test_download_success(tmp_path: Path) -> None:
    dummy = MagicMock()
    dummy.download.return_value = 0
    ctx = MagicMock()
    ctx.__enter__.return_value = dummy
    ctx.__exit__.return_value = False

    with patch("yt_audio_dl.download.YoutubeDL", return_value=ctx):
        download_best_audio("https://example.com/v=1", tmp_path)

    dummy.download.assert_called_once_with(["https://example.com/v=1"])


def test_download_maps_download_error(tmp_path: Path) -> None:
    dummy = MagicMock()

    def _dl(_urls: list[str]) -> int:
        raise DownloadError("network down")

    dummy.download.side_effect = _dl
    ctx = MagicMock()
    ctx.__enter__.return_value = dummy
    ctx.__exit__.return_value = False

    with patch("yt_audio_dl.download.YoutubeDL", return_value=ctx):
        with pytest.raises(RuntimeError, match="network down"):
            download_best_audio("https://example.com/x", tmp_path)


def test_download_maps_generic_exception(tmp_path: Path) -> None:
    dummy = MagicMock()
    dummy.download.side_effect = ValueError("bad thing")
    ctx = MagicMock()
    ctx.__enter__.return_value = dummy
    ctx.__exit__.return_value = False

    with patch("yt_audio_dl.download.YoutubeDL", return_value=ctx):
        with pytest.raises(RuntimeError, match="bad thing"):
            download_best_audio("https://example.com/x", tmp_path)


def test_download_nonzero_retcode(tmp_path: Path) -> None:
    dummy = MagicMock()
    dummy.download.return_value = 1
    ctx = MagicMock()
    ctx.__enter__.return_value = dummy
    ctx.__exit__.return_value = False

    with patch("yt_audio_dl.download.YoutubeDL", return_value=ctx):
        with pytest.raises(RuntimeError, match=r"download falhou \(código 1\)"):
            download_best_audio("https://example.com/x", tmp_path)


def test_download_propagates_keyboard_interrupt(tmp_path: Path) -> None:
    dummy = MagicMock()
    dummy.download.side_effect = KeyboardInterrupt()
    ctx = MagicMock()
    ctx.__enter__.return_value = dummy
    ctx.__exit__.return_value = False

    with patch("yt_audio_dl.download.YoutubeDL", return_value=ctx):
        with pytest.raises(KeyboardInterrupt):
            download_best_audio("https://example.com/x", tmp_path)
