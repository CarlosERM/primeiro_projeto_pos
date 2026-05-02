# Escopo do MVP

Objetivo: ferramenta de linha de comandos (CLI) que descarrega **áudio** de um vídeo do YouTube a partir de um **URL**, usando **uv** para dependências e **yt-dlp** como motor de download.

## Dentro do MVP

- Um único URL de vídeo (não playlist como fluxo principal).
- Saída em arquivo de áudio (formato “melhor áudio” disponível sem exigir conversões complexas no primeiro corte, salvo documentação de FFmpeg).
- CLI local: argumentos, `--help`, `--version`, `-o`/`--output`, códigos de saída úteis em erro.
- Documentação no repositório: [README na raiz](../README.md) e pasta **`docs/`** (este índice, MVP, backlog, decisões, arquitetura).
- Testes automatizados com **pytest** na pasta **`tests/`** (suíte sem rede; mocks para `YoutubeDL` e `main`). O ficheiro `test_gradio_app.py` só corre com Gradio instalado (`uv sync --group ui` ou `--all-groups`; caso contrário o teste é ignorado via `importorskip`).

## Fora do MVP

- Interface web **Gradio** (só áudio, mesmo motor que a CLI): grupo opcional **`ui`**, comando `yt-audio-dl-ui` — continua **fora do escopo mínimo** do MVP, mas está implementada; ver [README na raiz](../README.md#interface-web-gradio) e backlog **UI-01+** (feito).
- Gestão de contas / login YouTube.
- Fila, agendamento ou daemon.
- Suporte explícito a múltiplos URLs ou playlists (pode entrar em iterações futuras no backlog).
- Site de documentação estática (MkDocs, etc.) — Markdown no repo basta para o MVP.
- CI/CD (GitHub Actions, etc.) — pode ser adicionado depois no [backlog](backlog.md).

## Responsabilidade legal

Quem usa a ferramenta deve respeitar os **Termos de Serviço do YouTube**, direitos de autor e leis aplicáveis. O projeto é apenas conveniência técnica.
