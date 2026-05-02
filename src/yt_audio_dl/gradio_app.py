"""Interface web **Gradio** para descarregar **apenas áudio** (paridade com a CLI).

Requer o grupo de dependências ``ui`` (``gradio``). Executar::

    uv sync --group ui
    uv run yt-audio-dl-ui
"""

from __future__ import annotations

from pathlib import Path

from yt_audio_dl import _package_version
from yt_audio_dl.download import download_audio_from_url

_UI_DISCLAIMER = (
    "**Apenas áudio** (mesmo motor que `yt-audio-dl` na linha de comandos). "
    "Respeita os Termos de Serviço do YouTube e a legislação. "
    "Pode ser necessário **FFmpeg** no sistema para alguns formatos."
)


def _run_download(url: str, output_dir: str) -> str:
    """Executa o download e devolve mensagem para o utilizador (sem ``SystemExit``)."""
    out = Path((output_dir or "").strip() or ".").expanduser()
    try:
        download_audio_from_url(url, out)
    except ValueError as e:
        return f"**Erro:** {e}"
    except RuntimeError as e:
        return f"**Erro:** {e}"
    return f"**Concluído.** Áudio gravado em `{out.resolve()}`."


def launch(**kwargs: object) -> None:
    """Constrói a UI e abre o servidor Gradio (bloqueante até fechar).

    Args:
        **kwargs: Argumentos opcionais passados a ``gr.Blocks().launch()`` (ex. ``server_port``).
    """
    try:
        import gradio as gr
    except ImportError as e:
        raise RuntimeError(
            "Gradio não está instalado. Executa na raiz do projeto: "
            "`uv sync --group ui` (ou `uv sync --all-groups`)."
        ) from e
    if not hasattr(gr, "Blocks"):
        where = getattr(gr, "__file__", "?")
        ver = getattr(gr, "__version__", "?")
        raise RuntimeError(
            "O módulo `gradio` carregado não expõe `Blocks` (versão antiga, "
            "instalação incompleta ou outro pacote com o mesmo nome). "
            f"origem={where!s} __version__={ver!s}. "
            "Corre na raiz do repo: `uv sync --group ui`."
        )

    ver = _package_version()
    with gr.Blocks(title="yt-audio-dl") as demo:
        gr.Markdown(f"# yt-audio-dl — áudio (v{ver})")
        gr.Markdown(_UI_DISCLAIMER)
        url_in = gr.Textbox(
            label="URL do vídeo",
            placeholder="https://www.youtube.com/watch?v=…",
            lines=1,
        )
        out_in = gr.Textbox(
            label="Diretório de saída (equivalente a -o / --output)",
            value=str(Path.cwd()),
            lines=1,
        )
        status = gr.Markdown("*Pronto.*")
        go = gr.Button("Descarregar áudio", variant="primary")
        go.click(_run_download, inputs=[url_in, out_in], outputs=status)
    demo.launch(**kwargs)
