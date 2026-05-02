# Arquitetura (stub)

Este documento **cresce** por iteração. Quando existir código (`src/`, entrypoint, `YoutubeDL`), atualiza o diagrama e o texto para refletir a realidade (ver item **A-01** no [backlog](backlog.md)).

## Visão atual (placeholder)

Ainda não há pacote Python no repo. O fluxo previsto é: utilizador → CLI (`argparse`) → camada fina em torno de `yt_dlp.YoutubeDL` → disco.

## Diagrama mínimo (Mermaid)

```mermaid
flowchart LR
  user[Utilizador] --> cli[CLI]
  cli --> ytdlp[yt_dlp]
  ytdlp --> fs[Ficheiros]
```

## Notas

- **FFmpeg** pode ser necessário no sistema para certas combinações de formato / pós-processamento; documentar no README quando o download estiver implementado.
