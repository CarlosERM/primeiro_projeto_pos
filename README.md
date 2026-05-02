# posgrad — áudio de vídeos YouTube (CLI)

Ferramenta de linha de comandos para descarregar **áudio** a partir de um URL do YouTube, com dependências geridas por **[uv](https://docs.astral.sh/uv/)** e motor **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**. O pacote e o comando instalável entram nas iterações **U-01** e **U-02** do backlog.

## Documentação

Índice e planeamento: **[docs/README.md](docs/README.md)** (MVP, backlog, decisões com IA, arquitetura).

## Pré-requisitos

- **[uv](https://docs.astral.sh/uv/getting-started/installation/)** instalado.
- **Python 3.10+** (alinhado ao `requires-python` que será definido em **U-01**).

## Instalação e execução (após U-01 / U-02)

Quando existir `pyproject.toml` e o entrypoint da CLI:

```bash
cd /caminho/para/posgrad
uv sync
uv run <nome-do-comando> --help
```

Até lá, este repositório contém sobretudo documentação em `docs/`.

## FFmpeg

Para alguns formatos ou pós-processamento de áudio, o **FFmpeg** pode ser necessário no sistema (`ffmpeg` no `PATH`). Se um download falhar com erro relacionado com merge ou conversão, instala o FFmpeg (por exemplo via gestor de pacotes do SO) e tenta de novo.

## Uso legal

Quem usa esta ferramenta deve cumprir os **Termos de Serviço do YouTube**, respeitar **direitos de autor** e a legislação aplicável. O repositório não incentiva violação de termos ou de lei; é apenas uma base técnica.
