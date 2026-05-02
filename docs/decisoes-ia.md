# Decisões técnicas e prompts (apoio de IA)

Registo curto: **quando** se decidiu algo importante ou se usou um prompt que moldou o trabalho.

## Como preencher (template por entrada)

Copia o bloco abaixo para o fim do ficheiro e preenche.

```markdown
### YYYY-MM-DD — título curto

- **Contexto / prompt (resumo):** …
- **Decisão:** …
- **Alternativas consideradas:** …
- **Impacto:** …
```

---

## Entradas

### 2026-05-02 — Plano inicial do projeto

- **Contexto / prompt (resumo):** CLI Python com uv; download de áudio YouTube; docs com MVP, backlog por iterações, registo IA, Mermaid; entrega incremental guiada pelo backlog.
- **Decisão:** Motor de download via biblioteca **yt-dlp**; CLI com **argparse**; empacotamento com **uv** (`--package`, script entrypoint); documentação em Markdown em `docs/`; primeiro passo só documentação (esta fatia).
- **Alternativas consideradas:** Typer/Click (mais deps); invocar binário `yt-dlp` em subprocesso em vez de API Python; MkDocs para docs (adiado — fora do MVP).
- **Impacto:** Menos dependências; lockfile `uv.lock` fixa versões; backlog torna-se a referência para o que implementar a seguir.

### 2026-05-02 — U-01 e U-02 (pacote uv + CLI `--help`)

- **Contexto / prompt (resumo):** “Realizar a próxima etapa” do backlog (U-01; U-02 feito no mesmo ciclo por ser pequeno).
- **Decisão:** `uv init --package` com nome **`yt-audio-dl`**, pacote importável `yt_audio_dl`, `requires-python >=3.10`, dependência **`yt-dlp`** (lock em `uv.lock`). `main()` com `argparse` e texto de ajuda útil; download e URL ficam para **C-01/C-02**.
- **Alternativas consideradas:** Fazer só U-01 e deixar `main` a imprimir “Hello” até U-02 (rejeitado para evitar CLI vazia). Typer/Click (mantém-se argparse).
- **Impacto:** `uv sync` + `uv run yt-audio-dl --help` funcionam; README e `architecture.md` alinhados ao estado atual do código.
