# posgrad — áudio de vídeos YouTube (CLI + UI opcional)

Repositório de trabalho; o pacote instalável chama-se **`yt-audio-dl`**. Comandos: **`yt-audio-dl`** (CLI) e **`yt-audio-dl-ui`** (interface Gradio, grupo opcional **`ui`**); código em `src/yt_audio_dl/`.

Ferramenta de linha de comandos para descarregar **áudio** a partir de um URL do YouTube, com dependências geridas por **[uv](https://docs.astral.sh/uv/)** e motor **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**. A CLI grava no **diretório atual**, salvo **`-o` / `--output DIR`** (ver `--help`). A UI replica URL + diretório de saída (ver [Interface web (Gradio)](#interface-web-gradio)).

## Documentação

Índice e planejamento: **[docs/README.md](docs/README.md)** (MVP, backlog, decisões com IA, arquitetura).

## Uso de IA neste projeto

Este repositório foi desenvolvido com **assistência de ferramentas de IA** (por exemplo assistente no editor com modelos de linguagem), em particular para: planeamento e backlog incremental, implementação da CLI, do módulo de download e da **UI Gradio** opcional, **pytest** com mocks, docstrings no estilo Google, e revisão de documentação em **`docs/`**.

As decisões técnicas e resumos de prompts mais relevantes estão registados em **[docs/decisoes-ia.md](docs/decisoes-ia.md)**. O **autor humano** mantém a revisão final, o estado do backlog, os commits e a responsabilidade pelo comportamento do software. Sugere-se validar alterações com **`uv run pytest`** e, quando tocar em download real, testar manualmente no teu ambiente (rede, SSL, FFmpeg).

## Pré-requisitos

- **[uv](https://docs.astral.sh/uv/getting-started/installation/)** instalado.
- **Python 3.10+** (`requires-python` em `pyproject.toml`).

## Instalação e execução

```bash
cd /caminho/para/posgrad
uv sync
uv run yt-audio-dl --help
uv run yt-audio-dl --version
```

O `uv sync` materializa o ambiente em `.venv` conforme o `uv.lock`. O projeto declara **certifi** em runtime (útil em ambientes com cadeia SSL incompleta) além do **yt-dlp**.

Exemplo com diretório de saída explícito:

```bash
uv run yt-audio-dl -o ~/Music "https://www.youtube.com/watch?v=VIDEO_ID"
```

Se omitires `-o`, o arquivo fica no diretório em que o comando corre (`cwd`).

Com o ambiente já criado, podes também ativar `.venv` e chamar `yt-audio-dl` no `PATH` do venv.

## Interface web (Gradio)

Interface opcional **só para áudio** (mesmo fluxo que a CLI: URL + diretório de saída). Requer o grupo de dependências **`ui`** (inclui Gradio).

```bash
uv sync --group ui
uv run yt-audio-dl-ui
```

Abre o URL local que o Gradio imprime no terminal. Cumpre os mesmos avisos legais e de **FFmpeg** que a secção acima; não descarrega vídeo completo, apenas áudio alinhado ao `yt-audio-dl`.

Se aparecer erro do tipo `module 'gradio' has no attribute 'Blocks'`, o venv está a usar um **Gradio antigo ou errado**. Volta a instalar o lock do projeto: `uv sync --group ui` (na raiz do repo).

## Códigos de saída

| Código | Significado |
|--------|-------------|
| 0 | Sucesso |
| 1 | Falha de download, yt-dlp ou outro erro de execução |
| 2 | URL vazio após `strip`, ou falta do argumento obrigatório `url` (mensagem do `argparse` em inglês) |

Detalhes também aparecem no final de `yt-audio-dl --help`.

## Testes

O **pytest** está no grupo de dependências **`dev`** do `pyproject.toml`.

```bash
cd /caminho/para/posgrad
uv sync --all-groups
uv run pytest
```

Se `pytest` não estiver disponível após `uv sync`, usa `uv sync --group dev` ou `uv sync --all-groups`. A suíte cobre helpers da CLI, `main` (com mocks, sem rede), `download_audio_from_url` / `download_best_audio` com `YoutubeDL` mockado, e `gradio_app` quando Gradio está instalado (`importorskip` caso contrário).

## FFmpeg

Para alguns formatos ou pós-processamento de áudio, o **FFmpeg** pode ser necessário no sistema (`ffmpeg` no `PATH`). Se um download falhar com erro relacionado com merge ou conversão, instala o FFmpeg (por exemplo via gestor de pacotes do SO) e tenta de novo.

## Uso legal

Quem usa esta ferramenta deve cumprir os **Termos de Serviço do YouTube**, respeitar **direitos de autor** e a legislação aplicável. O repositório não incentiva violação de termos ou de lei; é apenas uma base técnica.
