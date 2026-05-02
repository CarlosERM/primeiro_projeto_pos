"""Testes do fluxo ``main`` sem rede (T-03)."""

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

import yt_audio_dl


def test_main_help_exits_zero(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["yt-audio-dl", "--help"])
    with pytest.raises(SystemExit) as exc:
        yt_audio_dl.main()
    assert exc.value.code == 0


def test_main_version_exits_zero(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["yt-audio-dl", "--version"])
    with pytest.raises(SystemExit) as exc:
        yt_audio_dl.main()
    assert exc.value.code == 0


def test_main_missing_url_arg_exits_nonzero(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["yt-audio-dl"])
    with pytest.raises(SystemExit) as exc:
        yt_audio_dl.main()
    assert exc.value.code == 2


def test_main_empty_url_exits_2_with_message(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.argv", ["yt-audio-dl", "   \t  "])
    with pytest.raises(SystemExit) as exc:
        yt_audio_dl.main()
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "yt-audio-dl:" in err
    assert "URL não pode ser vazio" in err


def test_main_success_calls_download(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    monkeypatch.setattr(
        "sys.argv",
        ["yt-audio-dl", "-o", str(out), "https://example.com/watch?v=abc"],
    )
    mock_dl = MagicMock()
    with patch.object(yt_audio_dl, "download_audio_from_url", mock_dl):
        yt_audio_dl.main()
    assert mock_dl.call_count == 1
    call_url, call_out = mock_dl.call_args[0]
    assert call_url == "https://example.com/watch?v=abc"
    assert Path(call_out) == out


def test_main_download_runtime_error_exits_1(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    monkeypatch.setattr(
        "sys.argv",
        ["yt-audio-dl", "-o", str(out), "https://example.com/x"],
    )

    def boom(_url: str, _out: Path) -> None:
        raise RuntimeError("ERROR: simulated yt-dlp failure")

    with patch.object(yt_audio_dl, "download_audio_from_url", side_effect=boom):
        with pytest.raises(SystemExit) as exc:
            yt_audio_dl.main()
    assert exc.value.code == 1
    err = capsys.readouterr().err
    assert "yt-audio-dl:" in err
    assert "simulated yt-dlp failure" in err
    assert "yt-audio-dl: ERROR:" not in err
