# Arquitetura

Documento alinhado ao código em [`src/yt_audio_dl/`](../src/yt_audio_dl/). O entrypoint do comando é **`yt_audio_dl:main`** ([`pyproject.toml`](../pyproject.toml) → `yt-audio-dl`).

## Módulos

| Arquivo | Responsabilidade |
|---------|------------------|
| [`__init__.py`](../src/yt_audio_dl/__init__.py) | `argparse`: `--version`, `-o`/`--output`, `url`; validação do URL; `_exit_error` / `_normalize_error_detail`; chama `download_best_audio`. |
| [`download.py`](../src/yt_audio_dl/download.py) | `download_best_audio(url, out_dir)`: resolve `out_dir`, `mkdir`, monta opções `YoutubeDL`, `download([url])`, mapeia exceções e `retcode` para `RuntimeError`. |

## Dependências externas

- **yt-dlp** (`YoutubeDL`): extração e download; formato `bestaudio/best`, `noplaylist`, `outtmpl` com `%(title)s [%(id)s].%(ext)s`.
- **FFmpeg** (opcional no SO): necessário para alguns fluxos de merge/conversão; ver [README](../README.md).

## Fluxo de componentes

```mermaid
flowchart TB
  subgraph initMod [yt_audio_dl___init__]
    mainFn[main]
    parse[_build_parser_e_parse_args]
    check{URL_apenas_espacos}
    exitErr[_exit_error_stderr]
  end
  subgraph dlMod [yt_audio_dl_download]
    dlFn[download_best_audio]
    ytdl[YoutubeDL_download]
  end
  fs[filesystem_out_dir]
  mainFn --> parse
  parse --> check
  check -->|sim| exitErr
  check -->|nao| dlFn
  dlFn --> ytdl
  ytdl --> fs
```

## Sequência (sucesso vs falha)

```mermaid
sequenceDiagram
  participant User as Utilizador
  participant Main as main
  participant DL as download_best_audio
  participant YD as YoutubeDL
  participant FS as disco
  User->>Main: argv
  Main->>Main: parse_args_strip
  alt URL vazio
    Main-->>User: stderr_codigo_2
  else URL valido
    Main->>DL: url_outDir
    DL->>DL: resolve_mkdir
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

A pasta [`tests/`](../tests/) contém a suíte **pytest** (`test_helpers.py`, `test_main_cli.py`, `test_download.py`, `test_smoke.py`). Os testes de CLI invocam `main` diretamente com `sys.argv` alterado e mocks, sem rede. Ver [README na raiz](../README.md#testes).

## Códigos de saída (`main`)

| Código | Situação |
|--------|----------|
| 0 | `download_best_audio` conclui sem `RuntimeError` |
| 1 | `RuntimeError` após download (yt-dlp, I/O, `retcode != 0`) |
| 2 | URL vazio após `strip` (`_exit_error`, código 2) ou erro de parse do `argparse` (ex.: falta o argumento `url`; mensagem frequentemente em inglês, código 2 nas versões atuais do CPython) |

`--version` e `--help` tratados pelo `argparse` (saída 0, sem passar por `download_best_audio`).
