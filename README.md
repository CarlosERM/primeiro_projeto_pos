# posgrad — áudio de vídeos YouTube (CLI)

Ferramenta de linha de comandos para descarregar **áudio** a partir de um URL do YouTube, com dependências geridas por **[uv](https://docs.astral.sh/uv/)** e motor **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**. O comando **`yt-audio-dl`** já está disponível; o URL e o download seguem o [backlog](docs/backlog.md) (C-01 em diante).

## Documentação

Índice e planeamento: **[docs/README.md](docs/README.md)** (MVP, backlog, decisões com IA, arquitetura).

## Pré-requisitos

- **[uv](https://docs.astral.sh/uv/getting-started/installation/)** instalado.
- **Python 3.10+** (`requires-python` em `pyproject.toml`).

## Instalação e execução

```bash
cd /caminho/para/posgrad
uv sync
uv run yt-audio-dl --help
```

Com o ambiente já criado, podes também usar `yt-audio-dl` dentro de `uv run` ou após `uv sync` ativar `.venv` e chamar o script no `PATH` do venv.

## FFmpeg

Para alguns formatos ou pós-processamento de áudio, o **FFmpeg** pode ser necessário no sistema (`ffmpeg` no `PATH`). Se um download falhar com erro relacionado com merge ou conversão, instala o FFmpeg (por exemplo via gestor de pacotes do SO) e tenta de novo.

## Uso legal

Quem usa esta ferramenta deve cumprir os **Termos de Serviço do YouTube**, respeitar **direitos de autor** e a legislação aplicável. O repositório não incentiva violação de termos ou de lei; é apenas uma base técnica.
