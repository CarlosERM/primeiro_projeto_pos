# Backlog por iterações (passos pequenos)

Cada linha é uma fatia fina. Só se implementa o que a linha descreve; depois atualiza-se o **Estado**.

Legenda de estado: `planeado` | `em curso` | `feito` | `bloqueado`

| ID | Entrega | Estado |
|----|---------|--------|
| G-01 | Repositório Git na raiz + `.gitignore` (Python/uv) + commit inicial | feito |
| D-01 | Pasta `docs/` + este ficheiro + `mvp.md` + `README.md` (docs) + template `decisoes-ia.md` + stub `architecture.md` | feito |
| D-02 | README na raiz do repo: como instalar com uv, link para `docs/README.md`, nota FFmpeg e ToS (mínimo) | planejado |
| U-01 | `uv init --package` (ou equivalente), `requires-python >=3.10`, `uv add yt-dlp`, `uv.lock` versionado | planejado |
| U-02 | Entrypoint CLI instalável; comando responde a `--help` (texto útil, mesmo sem download) | planejado |
| C-01 | Argumento posicional: URL; validação mínima (não vazio) | planejado |
| C-02 | Integração mínima `YoutubeDL`: download áudio “best” para directório configurável | planejado |
| C-03 | Opção `-o` / `--output` para directório de saída + default documentado | planejado |
| C-04 | `--version` + mensagens de erro em stderr + código de saída ≠ 0 em falha | planejado |
| A-01 | Actualizar `architecture.md` com diagrama alinhado ao código real | planejado |

## Próxima fatia sugerida

**D-02** — README na raiz (quando quiseres fechar o loop de “descobrir o projecto” sem ainda ter o CLI).

---

Ao concluir uma fatia: muda o estado na tabela e, se houver decisão técnica ou prompt relevante, adiciona entrada em [decisoes-ia.md](decisoes-ia.md).
