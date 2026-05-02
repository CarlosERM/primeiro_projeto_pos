# Escopo do MVP

Objetivo: ferramenta de linha de comandos (CLI) que descarrega **áudio** de um vídeo do YouTube a partir de um **URL**, usando **uv** para dependências e **yt-dlp** como motor de download.

## Dentro do MVP

- Um único URL de vídeo (não playlist como fluxo principal).
- Saída em arquivo de áudio (formato “melhor áudio” disponível sem exigir conversões complexas no primeiro corte, salvo documentação de FFmpeg).
- CLI local: argumentos, `--help`, `--version`, `-o`/`--output`, códigos de saída úteis em erro.
- Documentação no repositório: [README na raiz](../README.md) e pasta **`docs/`** (este índice, MVP, backlog, decisões, arquitetura).
- Testes automatizados com **pytest** na pasta **`tests/`** (suíte sem rede; mocks para `YoutubeDL` e `main`).

## Fora do MVP

- Interface gráfica / web: **Gradio** para colar URL e descarregar **apenas áudio** (mesmo motor que a CLI); opções alinhadas a URL + `-o` + versão visível — ver backlog **UI-01+**.
- Gestão de contas / login YouTube.
- Fila, agendamento ou daemon.
- Suporte explícito a múltiplos URLs ou playlists (pode entrar em iterações futuras no backlog).
- Site de documentação estática (MkDocs, etc.) — Markdown no repo basta para o MVP.
- CI/CD (GitHub Actions, etc.) — pode ser adicionado depois no [backlog](backlog.md).

## Responsabilidade legal

Quem usa a ferramenta deve respeitar os **Termos de Serviço do YouTube**, direitos de autor e leis aplicáveis. O projeto é apenas conveniência técnica.
