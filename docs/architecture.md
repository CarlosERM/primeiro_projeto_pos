# Arquitetura (stub)

Este documento **cresce** por iteração. Quando existir código (`src/`, entrypoint, `YoutubeDL`), atualiza o diagrama e o texto para refletir a realidade (ver item **A-01** no [backlog](backlog.md)).

## Visão atual

Pacote **`yt_audio_dl`** (comando `yt-audio-dl`): `argparse` em `src/yt_audio_dl/__init__.py` (`main`). Dependência **yt-dlp** declarada em `pyproject.toml`; integração `YoutubeDL` entra em **C-02**.

## Diagrama (Mermaid)

```mermaid
flowchart LR
  user[Utilizador] --> cli[yt_audio_dl_main]
  cli --> argparse[argparse]
  argparse --> ytdlp[yt_dlp_previsto]
  ytdlp --> fs[Disco]
```

## Notas

- **FFmpeg** pode ser necessário no sistema para certas combinações de formato / pós-processamento; documentar no README quando o download estiver implementado.
