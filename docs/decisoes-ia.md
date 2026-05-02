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

### 2026-05-02 — Plano inicial do projecto

- **Contexto / prompt (resumo):** CLI Python com uv; download de áudio YouTube; docs com MVP, backlog por iterações, registo IA, Mermaid; entrega incremental guiada pelo backlog.
- **Decisão:** Motor de download via biblioteca **yt-dlp**; CLI com **argparse**; empacotamento com **uv** (`--package`, script entrypoint); documentação em Markdown em `docs/`; primeiro passo só documentação (esta fatia).
- **Alternativas consideradas:** Typer/Click (mais deps); invocar binário `yt-dlp` em subprocesso em vez de API Python; MkDocs para docs (adiado — fora do MVP).
- **Impacto:** Menos dependências; lockfile `uv.lock` fixa versões; backlog torna-se a referência para o que implementar a seguir.
