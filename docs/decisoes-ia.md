# Decisões técnicas e prompts (apoio de IA)

Registro curto: **quando** se decidiu algo importante ou se usou um prompt que moldou o trabalho.

## Como preencher (template por entrada)

Copia o bloco abaixo para o fim do arquivo e preenche.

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

- **Contexto / prompt (resumo):** CLI Python com uv; download de áudio YouTube; docs com MVP, backlog por iterações, registro IA, Mermaid; entrega incremental guiada pelo backlog.
- **Decisão:** Motor de download via biblioteca **yt-dlp**; CLI com **argparse**; empacotamento com **uv** (`--package`, script entrypoint); documentação em Markdown em `docs/`; primeiro passo só documentação (esta fatia).
- **Alternativas consideradas:** Typer/Click (mais deps); invocar binário `yt-dlp` em subprocesso em vez de API Python; MkDocs para docs (adiado — fora do MVP).
- **Impacto:** Menos dependências; lockfile `uv.lock` fixa versões; backlog torna-se a referência para o que implementar a seguir.

### 2026-05-02 — U-01 e U-02 (pacote uv + CLI `--help`)

- **Contexto / prompt (resumo):** “Realizar a próxima etapa” do backlog (U-01; U-02 feito no mesmo ciclo por ser pequeno).
- **Decisão:** `uv init --package` com nome **`yt-audio-dl`**, pacote importável `yt_audio_dl`, `requires-python >=3.10`, dependência **`yt-dlp`** (lock em `uv.lock`). `main()` com `argparse` e texto de ajuda útil; download e URL ficam para **C-01/C-02**.
- **Alternativas consideradas:** Fazer só U-01 e deixar `main` a imprimir “Hello” até U-02 (rejeitado para evitar CLI vazia). Typer/Click (mantém-se argparse).
- **Impacto:** `uv sync` + `uv run yt-audio-dl --help` funcionam; README e `architecture.md` alinhados ao estado atual do código.

### 2026-05-02 — C-01 (argumento URL + não vazio)

- **Contexto / prompt (resumo):** Implementar C-01 do backlog.
- **Decisão:** Argumento posicional obrigatório `url`; após `parse_args()`, rejeitar `url` só com espaços ou vazio com mensagem em **stderr** e código **2**. Em C-02, usar `args.url.strip()` ao chamar `yt-dlp`.
- **Alternativas consideradas:** `nargs="?"` com mensagem customizada quando falta URL (mantém-se o erro padrão do `argparse` em inglês para URL em falta).
- **Impacto:** URL obrigatório e validado antes de qualquer download (C-02).

### 2026-05-02 — C-02 (`YoutubeDL`, melhor áudio)

- **Contexto / prompt (resumo):** Implementar C-02 do backlog.
- **Decisão:** Módulo **`download.py`** com `download_best_audio(url, out_dir)` usando `YoutubeDL` com `format` **`bestaudio/best`**, **`noplaylist`**, **`outtmpl`** `%(title)s [%(id)s].%(ext)s` em `out_dir`; em C-02 `main` usava **`Path.cwd()`** como destino (substituído por **`args.output`** em C-03). Erros do yt-dlp viram **`RuntimeError`** e saída **1** com prefixo `yt-audio-dl:` em stderr.
- **Alternativas consideradas:** `ba/b` em vez de `bestaudio/best` (equivalente na prática; mantém-se o estilo da documentação yt-dlp); pós-processar sempre para MP3 (exige FFmpeg — adiado).
- **Impacto:** Download funcional onde SSL/certificados do Python estiverem corretos; nome de arquivo legível e estável com id do vídeo.

### 2026-05-02 — C-03 (`-o` / `--output`)

- **Contexto / prompt (resumo):** Implementar C-03 do backlog.
- **Decisão:** Flags **`-o` / `--output`** com `type=Path`, **`default=Path.cwd()`** (avaliado ao construir o parser em cada execução de `main`), `metavar="DIR"`, texto de ajuda em português; `download_best_audio(url, args.output)`.
- **Alternativas consideradas:** `default=None` e resolver em `main` (equivalente; mantém-se `default=Path.cwd()` por simplicidade).
- **Impacto:** Destino explícito sem depender de `cd`; README e `architecture.md` atualizados.

### 2026-05-02 — C-04 (`--version`, erros, códigos de saída)

- **Contexto / prompt (resumo):** Implementar C-04 do backlog.
- **Decisão:** **`--version`** com `importlib.metadata.version("yt-audio-dl")` e fallback `0.0.0+unknown`. **`_exit_error(detail, code)`** centraliza prefixo `yt-audio-dl:` em stderr. **`_normalize_error_detail`** remove prefixo `ERROR:` duplicado vindo do yt-dlp. Epilog do `--help` + tabela no README com códigos **0 / 1 / 2** (2 só URL vazio).
- **Alternativas consideradas:** Duplicar versão literal no código (rejeitado; fonte de verdade = metadata do pacote instalado).
- **Impacto:** Comportamento de falha documentado e mensagens um pouco mais limpas em stderr.

### 2026-05-02 — A-01 (`architecture.md` final)

- **Contexto / prompt (resumo):** Fechar A-01 do backlog — diagramas alinhados ao código real.
- **Decisão:** `architecture.md` deixa de ser “stub”: tabela de módulos com links para `__init__.py` e `download.py`, dependências (yt-dlp, FFmpeg), **flowchart TB** por arquivo/função, **sequenceDiagram** com ramos URL vazio / sucesso / `RuntimeError`, tabela de códigos de saída + nota sobre `--help`/`--version`.
- **Alternativas consideradas:** Um único diagrama (optou-se por fluxo + sequência para leitura diferente).
- **Impacto:** Onboarding e revisões técnicas podem usar só este arquivo como mapa do MVP.

### 2026-05-02 — DOC-01 (docstrings estilo Google)

- **Contexto / prompt (resumo):** Implementar DOC-01 do backlog.
- **Decisão:** Docstrings no **padrão Google** em ``__init__.py`` e ``download.py``: resumo no módulo; ``Args`` / ``Returns`` / ``Raises`` / ``Note`` nas funções públicas e helpers usados pela CLI; sem diretivas Sphinx (``:func:``, etc.) para manter o texto legível fora do Sphinx.
- **Alternativas consideradas:** Estilo **NumPy** (mais verboso); **Sphinx** só em docs separados (adiado).
- **Impacto:** Contrato e códigos de saída documentados no próprio código; prepara T-02+ com asserções mais claras.

### 2026-05-02 — T-01 (pytest + pasta `tests/`)

- **Contexto / prompt (resumo):** Implementar T-01 do backlog.
- **Decisão:** ``uv add --dev pytest`` no grupo **``dev``**; ``[tool.pytest.ini_options]`` com ``testpaths = [\"tests\"]``; ``tests/conftest.py`` mínimo; ``tests/test_smoke.py`` com import do pacote e ``main`` callable; ``uv run pytest`` no CI local.
- **Alternativas consideradas:** ``unittest`` apenas (rejeitado; pytest alinha com T-02+ e ecossistema comum).
- **Impacto:** README com secção **Testes**; lockfile inclui pytest e dependências transitivas.

### 2026-05-02 — T-02 a T-04 (bateria de testes sem rede)

- **Contexto / prompt (resumo):** Pedido para testes unitários que verifiquem caminhos certo e erro.
- **Decisão:** Arquivos ``tests/test_helpers.py`` (``_normalize_error_detail``, ``_package_version`` com ``patch``; ``download_audio_from_url`` com mock de ``download_best_audio``), ``tests/test_main_cli.py`` (``main`` com ``monkeypatch`` de ``sys.argv`` + mock de ``download_audio_from_url``; ``--help``/``--version``; URL vazio; ``RuntimeError`` → código 1 e stderr normalizado), ``tests/test_download.py`` (``YoutubeDL`` mockado: sucesso, ``DownloadError``, exceção genérica, ``retcode != 0``, ``KeyboardInterrupt``).
- **Alternativas consideradas:** Só subprocesso para CLI (mais lento; mantém-se invocação directa de ``main``).
- **Impacto:** ``uv run pytest`` cobre lógica principal sem YouTube nem rede.

### 2026-05-02 — Backlog UI Gradio (só áudio)

- **Contexto / prompt (resumo):** Adicionar ao backlog interface Gradio com paridade às opções da CLI; confirmação de que **só áudio** (não vídeo completo).
- **Decisão:** Linhas **UI-01** a **UI-04**: dependência **Gradio** (grupo ``ui``), app mínima com URL + diretório de saída + download partilhado com a CLI (``download_audio_from_url``), versão visível; refactor partilhado se necessário; entrypoint e docs; [mvp.md](mvp.md) atualizado em **Fora do MVP** com referência ao backlog.
- **Alternativas consideradas:** Streamlit (não escolhido neste registo); download de vídeo completo (rejeitado — mantém-se áudio como a CLI).
- **Impacto:** Planeamento no backlog; implementação registada na entrada **«Implementação Gradio (UI-01..UI-04)»** abaixo.

### 2026-05-02 — Implementação Gradio (UI-01..UI-04)

- **Contexto / prompt (resumo):** Implementar a interface Gradio só **áudio**, paridade com a CLI, e registar em `docs/` no mesmo estilo dos exemplos (backlog, decisões, README, arquitetura).
- **Decisão:** ``download_audio_from_url(url, out_dir)`` em ``download.py`` (``strip``, ``ValueError`` se vazio, depois ``download_best_audio``); ``main`` chama essa função (código 2 em ``ValueError``). Módulo ``gradio_app.py``: URL, diretório de saída, Markdown com sucesso/erro, versão via ``_package_version``; ``launch()`` importa ``gradio`` de forma tardia, verifica ``gr.Blocks`` e mensagens de erro claras se faltar UI ou houver pacote incompatível; ``demo.launch``. Script ``yt-audio-dl-ui`` em ``[project.scripts]``. Testes: ``test_main_cli`` / ``test_helpers`` ajustados; ``test_gradio_app.py`` com ``pytest.importorskip("gradio")``.
- **Alternativas consideradas:** Duplicar validação só na UI (rejeitado — partilha com a CLI).
- **Impacto:** ``uv sync --group ui`` + ``uv run yt-audio-dl-ui``; documentação e backlog **feito** para UI-01..UI-04.

### 2026-05-02 — Versão 1.0.0 do pacote

- **Contexto / prompt (resumo):** Subir a versão do programa para **1.0.0**, registar e commitar.
- **Decisão:** ``version = "1.0.0"`` em ``pyproject.toml``; ``uv lock`` para alinhar ``uv.lock`` (metadados do pacote editável ``yt-audio-dl``); exemplo na docstring de ``_package_version`` em ``__init__.py``; linha **V-01** no [backlog.md](backlog.md) como **feito**.
- **Alternativas consideradas:** Manter **0.1.0** até haver tag/release formal (rejeitado neste pedido).
- **Impacto:** ``yt-audio-dl --version`` e metadados do pacote reportam **1.0.0** após ``uv sync`` / reinstalação.
