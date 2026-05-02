"""CLI para descarregar áudio de vídeos do YouTube (yt-dlp)."""

from __future__ import annotations

import argparse
import sys


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="yt-audio-dl",
        description=(
            "Descarrega o melhor áudio disponível de um vídeo do YouTube. "
            "O download entra na iteração C-02 do backlog."
        ),
        epilog="Documentação no repositório: docs/README.md",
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
