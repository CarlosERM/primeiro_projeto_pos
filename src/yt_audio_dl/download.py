"""Download de áudio via yt-dlp."""

from __future__ import annotations

from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


def download_best_audio(url: str, out_dir: Path) -> None:
    """Descarrega o melhor áudio disponível para um único URL para ``out_dir``."""
    resolved = out_dir.resolve()
    resolved.mkdir(parents=True, exist_ok=True)
    opts: dict = {
        "format": "bestaudio/best",
        "outtmpl": str(resolved / "%(title)s [%(id)s].%(ext)s"),
        "noplaylist": True,
    }
    try:
        with YoutubeDL(opts) as ydl:
            retcode = ydl.download([url])
    except DownloadError as e:
        raise RuntimeError(str(e)) from e
    except (KeyboardInterrupt, BrokenPipeError):
        raise
    except Exception as e:
        raise RuntimeError(str(e)) from e
    if retcode != 0:
        raise RuntimeError(f"download falhou (código {retcode})")
