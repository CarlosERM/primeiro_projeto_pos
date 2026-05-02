"""Download de arquivos de áudio usando a API Python do yt-dlp.

O módulo encapsula ``yt_dlp.YoutubeDL`` com opções fixas adequadas a um
único vídeo (sem playlist) e ao melhor stream de áudio disponível.
"""

from __future__ import annotations

from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


def download_best_audio(url: str, out_dir: Path) -> None:
    """Descarrega o melhor áudio disponível para um URL para o diretório dado.

    Cria ``out_dir`` (e pais) se não existir, resolve caminhos relativos e
    grava arquivos com o modelo ``%(title)s [%(id)s].%(ext)s``.

    Args:
        url: Endereço HTTP(S) do vídeo (normalmente YouTube), já validado
            (não vazio) pelo chamador.
        out_dir: Diretório de destino; pode ser relativo ao diretório de
            trabalho atual.

    Raises:
        RuntimeError: Se o yt-dlp sinalizar falha (``DownloadError``, outras
            exceções durante o download, ou código de retorno interno
            diferente de ``0``).
        KeyboardInterrupt: Re-lançado sem alteração (interrupção pelo utilizador).
        BrokenPipeError: Re-lançado sem alteração (por exemplo pipe de saída fechado).

    Note:
        Para alguns formatos ou pós-processamento pode ser necessário FFmpeg
        instalado no sistema; mensagens de erro do yt-dlp aparecem no fluxo
        normal do downloader.
    """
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


def download_audio_from_url(url: str, out_dir: Path) -> None:
    """Valida o URL (não vazio após ``strip``) e descarrega o melhor áudio.

    Função partilhada pela CLI e pela interface Gradio (UI).

    Args:
        url: URL bruto; espaços nas pontas são removidos antes da validação.
        out_dir: Diretório de destino (equivalente à opção ``-o`` da CLI).

    Raises:
        ValueError: Se, após ``strip``, o URL for vazio.
        RuntimeError: Propagado de ``download_best_audio`` em falhas do yt-dlp
            ou código de retorno não zero.
        KeyboardInterrupt: Propagado a partir de ``download_best_audio``.
        BrokenPipeError: Propagado a partir de ``download_best_audio``.
    """
    cleaned = (url or "").strip()
    if not cleaned:
        raise ValueError("URL não pode ser vazio.")
    download_best_audio(cleaned, out_dir)
