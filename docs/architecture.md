# Arquitetura

Documento alinhado ao código em [`src/yt_audio_dl/`](../src/yt_audio_dl/). Entrypoints: **`yt_audio_dl:main`** → `yt-audio-dl`; **`yt_audio_dl.gradio_app:launch`** → `yt-audio-dl-ui` ([`pyproject.toml`](../pyproject.toml)).

## Módulos

| Arquivo | Responsabilidade |
|---------|------------------|
| [`__init__.py`](../src/yt_audio_dl/__init__.py) | `argparse`: `--version`, `-o`/`--output`, `url`; `_exit_error` / `_normalize_error_detail`; chama `download_audio_from_url`. |
| [`download.py`](../src/yt_audio_dl/download.py) | `download_audio_from_url`: valida URL (`strip`, não vazio) e chama `download_best_audio`. `download_best_audio`: `YoutubeDL`, `outtmpl`, erros → `RuntimeError`. |
| [`gradio_app.py`](../src/yt_audio_dl/gradio_app.py) | UI Gradio (grupo `ui`): URL + diretório de saída; `_run_download` chama `download_audio_from_url`; mensagens em Markdown (sem `SystemExit`). Em `launch()`, `import gradio` e verificação de `gr.Blocks` (Gradio ≥6; evita `AttributeError` silencioso com pacote errado). |

## Dependências externas

- **yt-dlp** (`YoutubeDL`): extração e download; formato `bestaudio/best`, `noplaylist`, `outtmpl` com `%(title)s [%(id)s].%(ext)s`.
- **FFmpeg** (opcional no SO): necessário para alguns fluxos de merge/conversão; ver [README](../README.md).
- **Gradio** (grupo `ui`): servidor local da interface web; ver [README](../README.md#interface-web-gradio).

## Fluxo de componentes (CLI)

```mermaid
flowchart TB
  subgraph initMod [yt_audio_dl___init__]
    mainFn[main]
    parse[_build_parser_e_parse_args]
    exitErr[_exit_error_stderr]
  end
  subgraph dlMod [yt_audio_dl_download]
    dafn[download_audio_from_url]
    dlFn[download_best_audio]
    ytdl[YoutubeDL_download]
  end
  fs[filesystem_out_dir]
  mainFn --> parse
  parse --> dafn
  dafn -->|URL_invalido_ValueError| exitErr
  dafn -->|URL_ok| dlFn
  dlFn -->|RuntimeError| exitErr
  dlFn --> ytdl
  ytdl --> fs
```

## Interface Gradio

```mermaid
flowchart LR
  subgraph uiMod [yt_audio_dl_gradio_app]
    launchFn[launch]
    runFn[_run_download]
  end
  dafn2[download_audio_from_url]
  launchFn --> runFn
  runFn --> dafn2
```

Dependência opcional: `uv sync --group ui`.

## Sequência (sucesso vs falha)

```mermaid
sequenceDiagram
  participant User as Utilizador
  participant Main as main
  participant DL as download_audio_from_url
  participant YD as YoutubeDL
  participant FS as disco
  User->>Main: argv
  Main->>Main: parse_args_strip
  Main->>DL: url_outDir
  alt URL vazio_apos_strip
    DL-->>Main: ValueError
    Main-->>User: stderr_codigo_2
  else URL valido
    DL->>YD: download_lista_url
    YD->>FS: gravar_audio
    YD-->>DL: retcode
    alt retcode_neq_0_ou_excecao
      DL-->>Main: RuntimeError
      Main-->>User: stderr_codigo_1
    else sucesso
      DL-->>Main: return
      Main-->>User: codigo_0
    end
  end
```

`KeyboardInterrupt` e `BrokenPipeError` propagam-se a partir de `download_best_audio` (não são convertidos em `RuntimeError`).

## Testes

A pasta [`tests/`](../tests/) contém a suíte **pytest** (`test_helpers.py`, `test_main_cli.py`, `test_download.py`, `test_smoke.py`, `test_gradio_app.py`). Os testes de CLI invocam `main` diretamente com `sys.argv` alterado e mocks, sem rede; `test_gradio_app.py` usa `importorskip("gradio")`. Ver [README na raiz](../README.md#testes).

## Códigos de saída (`main`)

| Código | Situação |
|--------|----------|
| 0 | `download_audio_from_url` conclui sem `RuntimeError` |
| 1 | `RuntimeError` após download (yt-dlp, I/O, `retcode != 0`) |
| 2 | `ValueError` (URL vazio) ou erro de parse do `argparse` (ex.: falta o argumento `url`; mensagem frequentemente em inglês, código 2 nas versões atuais do CPython) |

`--version` e `--help` tratados pelo `argparse` (saída 0, sem passar por `download_audio_from_url`).
