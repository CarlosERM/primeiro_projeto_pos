# Escopo do MVP

Objetivo: ferramenta de linha de comandos (CLI) que descarrega **áudio** de um vídeo do YouTube a partir de um **URL**, usando **uv** para dependências e **yt-dlp** como motor de download.

## Dentro do MVP

- Um único URL de vídeo (não playlist como fluxo principal).
- Saída em ficheiro de áudio (formato “melhor áudio” disponível sem exigir conversões complexas no primeiro corte, salvo documentação de FFmpeg).
- CLI local: argumentos, `--help`, códigos de saída úteis em erro.
- Documentação mínima no repositório (`docs/`, README na raiz quando o backlog o pedir).

## Fora do MVP

- Interface gráfica.
- Gestão de contas / login YouTube.
- Fila, agendamento ou daemon.
- Suporte explícito a múltiplos URLs ou playlists (pode entrar em iterações futuras no backlog).
- Site de documentação estática (MkDocs, etc.) — Markdown no repo basta para o MVP.

## Responsabilidade legal

Quem usa a ferramenta deve respeitar os **Termos de Serviço do YouTube**, direitos de autor e leis aplicáveis. O projeto é apenas conveniência técnica.
