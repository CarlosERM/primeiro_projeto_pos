"""CLI para descarregar áudio de vídeos do YouTube (yt-dlp)."""

from __future__ import annotations

import argparse
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from yt_audio_dl.download import download_best_audio

_PACKAGE_NAME = "yt-audio-dl"


def _package_version() -> str:
    try:
        return version(_PACKAGE_NAME)
    except PackageNotFoundError:
        return "0.0.0+unknown"


def _normalize_error_detail(msg: str) -> str:
    """Remove prefixo redundante ``ERROR:`` típico das mensagens do yt-dlp."""
    s = str(msg).strip()
    if s.upper().startswith("ERROR:"):
        return s[6:].lstrip()
    return s


def _exit_error(detail: str, *, code: int = 1) -> None:
    print(f"yt-audio-dl: {detail}", file=sys.stderr)
    raise SystemExit(code)


def _build_parser() -> argparse.ArgumentParser:
    epilog = (
        "Códigos de saída: 0 sucesso; 1 falha de download ou yt-dlp; 2 URL vazio (só espaços). "
        "Documentação: docs/README.md"
    )
    parser = argparse.ArgumentParser(
        prog="yt-audio-dl",
        description=(
            "Descarrega o melhor áudio disponível de um vídeo do YouTube. "
            "Por omissão os arquivos vão para o diretório atual; usa -o para outro destino."
        ),
        epilog=epilog,
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {_package_version()}",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path.cwd(),
        metavar="DIR",
        help="Diretório de saída (por omissão: diretório atual de trabalho).",
    )
    parser.add_argument(
        "url",
        help="URL do vídeo no YouTube.",
    )
    return parser


def main() -> None:
    args = _build_parser().parse_args()
    if not args.url.strip():
        _exit_error("URL não pode ser vazio.", code=2)
    url = args.url.strip()
    try:
        download_best_audio(url, args.output)
    except RuntimeError as e:
        _exit_error(_normalize_error_detail(str(e)), code=1)
