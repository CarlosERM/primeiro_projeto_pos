"""Interface de linha de comandos para descarregar áudio de vídeos do YouTube.

Este pacote expõe ``main`` como entrypoint do comando ``yt-audio-dl`` (ver
``pyproject.toml``). A lógica de download está no módulo ``yt_audio_dl.download``.

Códigos de saída de ``main`` (via ``SystemExit``):

    * ``0`` — download concluído com sucesso.
    * ``1`` — falha de download ou erro do yt-dlp (mensagem em stderr).
    * ``2`` — URL vazio após remover espaços nas pontas.

``--help`` e ``--version`` são tratados pelo ``argparse`` e também terminam
com código ``0`` sem invocar o download.
"""

from __future__ import annotations

import argparse
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from yt_audio_dl.download import download_best_audio

_PACKAGE_NAME = "yt-audio-dl"


def _package_version() -> str:
    """Devolve a versão instalada do pacote ``yt-audio-dl``.

    Returns:
        Versão semântica lida dos metadados do pacote (por exemplo ``0.1.0``).

    Note:
        Se o pacote não estiver instalado nos metadados (por exemplo execução
        atípica), devolve ``0.0.0+unknown``.
    """
    try:
        return version(_PACKAGE_NAME)
    except PackageNotFoundError:
        return "0.0.0+unknown"


def _normalize_error_detail(msg: str) -> str:
    """Remove um prefixo ``ERROR:`` inicial típico das mensagens do yt-dlp.

    Evita duplicar o prefixo quando a mensagem já é mostrada com
    ``yt-audio-dl: ...`` em stderr.

    Args:
        msg: Texto bruto da exceção ou mensagem de erro.

    Returns:
        ``msg`` sem espaços à volta; se começar por ``ERROR:`` (ignorando
        maiúsculas/minúsculas no prefixo), devolve o resto sem esse prefixo.
    """
    s = str(msg).strip()
    if s.upper().startswith("ERROR:"):
        return s[6:].lstrip()
    return s


def _exit_error(detail: str, *, code: int = 1) -> None:
    """Escreve erro em stderr e termina o processo.

    Args:
        detail: Texto após o prefixo ``yt-audio-dl: `` (uma linha em stderr).
        code: Código POSIX de saída. Usa ``2`` para URL vazio e ``1`` para
            falhas de download ou outras execuções inválidas tratadas aqui.

    Raises:
        SystemExit: Sempre, com o ``code`` indicado.
    """
    print(f"yt-audio-dl: {detail}", file=sys.stderr)
    raise SystemExit(code)


def _build_parser() -> argparse.ArgumentParser:
    """Constrói o ``ArgumentParser`` com flags, URL posicional e textos de ajuda.

    Returns:
        Parser configurado com ``--version``, ``-o``/``--output`` e o
        argumento posicional ``url``.
    """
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
    """Ponto de entrada da CLI: parse de argumentos, validação e download.

    Fluxo resumido:

        1. Faz parse dos argumentos (inclui ``--help`` / ``--version``, que
           terminam dentro do ``argparse``).
        2. Se ``url`` for vazio após ``strip``, termina com código ``2``.
        3. Chama ``download_best_audio``; em caso de ``RuntimeError``,
           normaliza a mensagem e termina com código ``1``.

    Raises:
        SystemExit: Código ``2`` (URL vazio), ``1`` (falha de download ou
            erro propagado como ``RuntimeError``), ou o código definido pelo
            ``argparse`` para ajuda/versão (normalmente ``0``).

    Note:
        ``KeyboardInterrupt`` e ``BrokenPipeError`` vindos da camada de
        download propagam-se sem serem convertidos em ``RuntimeError``.
    """
    args = _build_parser().parse_args()
    if not args.url.strip():
        _exit_error("URL não pode ser vazio.", code=2)
    url = args.url.strip()
    try:
        download_best_audio(url, args.output)
    except RuntimeError as e:
        _exit_error(_normalize_error_detail(str(e)), code=1)
