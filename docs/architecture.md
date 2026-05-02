# Arquitetura (stub)

Este documento **cresce** por iteração. Quando existir código (`src/`, entrypoint, `YoutubeDL`), atualiza o diagrama e o texto para refletir a realidade (ver item **A-01** no [backlog](backlog.md)).

## Visão atual

Pacote **`yt_audio_dl`** (comando `yt-audio-dl`): `argparse` e `main` em `__init__.py`; download em **`download.py`** com `yt_dlp.YoutubeDL` (`format` `bestaudio/best`, `noplaylist`, `outtmpl` com título e id). Diretório de saída: **`--output` / `-o`** (default: **diretório atual** no momento da execução).

## Diagrama (Mermaid)

```mermaid
flowchart LR
  user[Utilizador] --> cli[yt_audio_dl_main]
  cli --> argparse[argparse]
  cli --> dl[download_best_audio]
  dl --> ytdlp[YoutubeDL]
  ytdlp --> fs[Disco]
```

## Códigos de saída (`main`)

| Código | Origem |
|--------|--------|
| 0 | Download concluído com sucesso |
| 1 | `RuntimeError` após `download_best_audio` (yt-dlp, I/O, retcode ≠ 0) |
| 2 | URL vazio após `strip` |

## Notas

- **FFmpeg** pode ser necessário no sistema para certas combinações de formato / pós-processamento (ver README).
