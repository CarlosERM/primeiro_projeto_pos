# Backlog por iterações (passos pequenos)

Cada linha é uma fatia fina. Só se implementa o que a linha descreve; depois atualiza-se o **Estado**.

Legenda de estado: `planeado` | `em curso` | `feito` | `bloqueado`

| ID | Entrega | Estado |
|----|---------|--------|
| G-01 | Repositório Git na raiz + `.gitignore` (Python/uv) + commit inicial | feito |
| D-01 | Pasta `docs/` + este ficheiro + `mvp.md` + `README.md` (docs) + template `decisoes-ia.md` + stub `architecture.md` | feito |
| D-02 | README na raiz do repo: como instalar com uv, link para `docs/README.md`, nota FFmpeg e ToS (mínimo) | feito |
| U-01 | `uv init --package` (ou equivalente), `requires-python >=3.10`, `uv add yt-dlp`, `uv.lock` versionado | feito |
| U-02 | Entrypoint CLI instalável; comando responde a `--help` (texto útil, mesmo sem download) | feito |
| C-01 | Argumento posicional: URL; validação mínima (não vazio) | feito |
| C-02 | Integração mínima `YoutubeDL`: download áudio “best” para diretório configurável | feito |
| C-03 | Opção `-o` / `--output` para diretório de saída + default documentado | feito |
| C-04 | `--version` + mensagens de erro em stderr + código de saída ≠ 0 em falha | feito |
| A-01 | Atualizar `architecture.md` com diagrama alinhado ao código real | feito |
| DOC-01 | Docstrings no padrão **Google** em `src/yt_audio_dl/__init__.py` e `download.py` (módulo, funções; `Args` / `Returns` / `Raises` onde aplicável) | feito |
| T-01 | `uv add --dev pytest`; pasta `tests/` (ex. `conftest.py` mínimo); `uv run pytest` a passar (smoke ou 1 teste trivial) | feito |
| T-02 | Testes unitários: `_normalize_error_detail`, `_package_version` (com mocks) | planejado |
| T-03 | Testes CLI: `--help` / `--version` (0); URL vazio → 2 + stderr; URL válido com `YoutubeDL` mockado → 0 | planejado |
| T-04 | Testes `download_best_audio` com `YoutubeDL` mockado: sucesso (`retcode` 0); erros (`DownloadError`, exceção, `retcode` ≠ 0) → `RuntimeError` | planejado |

## Próxima fatia sugerida

**T-02** — Testes unitários de `_normalize_error_detail` e `_package_version` (com mocks). Outras ideias (playlists, CI, etc.) continuam a entrar como novas linhas ou em [mvp.md](mvp.md).

---

Ao concluir uma fatia: muda o estado na tabela e, se houver decisão técnica ou prompt relevante, adiciona entrada em [decisoes-ia.md](decisoes-ia.md).
