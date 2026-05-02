"""CLI para descarregar áudio de vídeos do YouTube (yt-dlp)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from yt_audio_dl.download import download_best_audio


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="yt-audio-dl",
        description=(
            "Descarrega o melhor áudio disponível de um vídeo do YouTube. "
            "Por omissão os arquivos vão para o diretório atual; usa -o para outro destino."
        ),
        epilog="Documentação no repositório: docs/README.md",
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
        print("yt-audio-dl: URL não pode ser vazio.", file=sys.stderr)
        raise SystemExit(2)
    url = args.url.strip()
    try:
        download_best_audio(url, args.output)
    except RuntimeError as e:
        print(f"yt-audio-dl: {e}", file=sys.stderr)
        raise SystemExit(1) from e
