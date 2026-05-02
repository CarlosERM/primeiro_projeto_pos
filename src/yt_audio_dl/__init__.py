"""CLI para descarregar áudio de vídeos do YouTube (yt-dlp)."""

from __future__ import annotations

import argparse


def _build_parser() -> argparse.ArgumentParser:
    return argparse.ArgumentParser(
        prog="yt-audio-dl",
        description=(
            "Descarrega o melhor áudio disponível de um vídeo do YouTube. "
            "O URL e o download entram nas iterações C-01 e C-02 do backlog."
        ),
        epilog="Documentação no repositório: docs/README.md",
    )


def main() -> None:
    parser = _build_parser()
    parser.parse_args()
