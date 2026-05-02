# Backlog por iterações (passos pequenos)

Cada linha é uma fatia fina. Só se implementa o que a linha descreve; depois atualiza-se o **Estado**.

Legenda de estado: `planejado` | `em curso` | `feito` | `bloqueado`

| ID | Entrega | Estado |
|----|---------|--------|
| G-01 | Repositório Git na raiz + `.gitignore` (Python/uv) + commit inicial | feito |
| D-01 | Pasta `docs/` + este arquivo + `mvp.md` + `README.md` (docs) + template `decisoes-ia.md` + stub `architecture.md` | feito |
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
| T-02 | Testes unitários: `_normalize_error_detail`, `_package_version` (com mocks) | feito |
| T-03 | Testes CLI: `--help` / `--version` (0); URL vazio → 2 + stderr; URL válido com `YoutubeDL` mockado → 0 | feito |
| T-04 | Testes `download_best_audio` com `YoutubeDL` mockado: sucesso (`retcode` 0); erros (`DownloadError`, exceção, `retcode` ≠ 0) → `RuntimeError` | feito |
| UI-01 | `uv add gradio` no grupo opcional **`ui`** (ou equivalente); módulo Gradio (ex. `src/yt_audio_dl/gradio_app.py`) simples e funcional: colar **URL**, campo **diretório de saída** (par `-o`/`--output`), botão para descarregar **só áudio** (mesmo fluxo que a CLI: `download_audio_from_url` → `download_best_audio`); mensagem sucesso/erro; texto com **versão** do pacote (par `--version`) | feito |
| UI-02 | Refatoração mínima se necessário: função partilhada (ex. validar URL + chamar download) usada por `main` e pela UI, sem duplicar lógica | feito |
| UI-03 | Entrypoint **`yt-audio-dl-ui`** (ou nome acordado) em `[project.scripts]`; README: `uv sync --group ui`, `uv run …`, notas ToS/FFmpeg | feito |
| UI-04 | (Opcional) smoke test ou nota de teste manual; atualizar `docs/architecture.md` com caixa Gradio | feito |
| V-01 | Versão do pacote **1.0.0** em `[project] version` (`pyproject.toml`) + `uv.lock`; docstring de exemplo em `_package_version`; registo em [decisoes-ia.md](decisoes-ia.md) | feito |

## Próxima fatia sugerida

Iterações novas conforme necessidade (ex.: CI, playlists, melhorias na UI). **V-01** concluído — release **1.0.0**. O núcleo **CLI + UI opcional Gradio** está coberto por **C-*** e **UI-*** concluídos.

---

Ao concluir uma fatia: muda o estado na tabela e, se houver decisão técnica ou prompt relevante, adiciona entrada em [decisoes-ia.md](decisoes-ia.md).
