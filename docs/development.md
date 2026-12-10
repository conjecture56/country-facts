# Guía de desarrollo

Convenciones técnicas y de flujo de trabajo para mantener `country-facts` simple, reproducible y auditable.

## Flujo de Git

- **Modelo:** *Trunk-Based Development* con `main` como única rama principal siempre estable.
- **Ramas de trabajo:** cortas y enfocadas por tarea o issue con el formato `<tipo>/<descripcion-corta-en-kebab-case>`, por ejemplo:
  - `feat/ingest-wdi-economy`
  - `fix/pip-argentina-urban-flag`
  - `docs/data-dictionary`
  - `chore/bootstrap-project-structure`
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).

## Entorno y verificaciones

El proyecto usa [`uv`](https://docs.astral.sh/uv/) con Python `>=3.12`.

```bash
# Instalar o sincronizar dependencias
uv sync

# Ejecutar tests
uv run pytest

# Verificar estilo y linting
uv run ruff check .
uv run ruff format --check .
```

## Arquitectura de datos (KISS)

1. **`data/raw/` (no versionado):** respuestas originales de APIs o descargas oficiales sin alteración manual.
2. **`data/processed/` (no versionado):** tablas armonizadas en formato **Parquet** (`pyarrow`), preservando tipos nulables explícitos y columnas de metadatos metodológicos (cobertura geográfica, consolidación fiscal, estado del dato).
3. **Cruces y análisis:**
   - **DuckDB** (*in-memory* sobre `data/processed/*.parquet`) para filtrar archivos masivos y cruzar bloques con SQL auditable (`country_facts.storage.query_processed`).
   - **Pandas** para transformaciones en Python y visualización (`matplotlib` / `seaborn`).
4. **Notebooks (`notebooks/`):** sincronizadas mediante **Jupytext** (`ipynb,py:percent`). Solo se versionan los archivos `.py` para garantizar revisiones limpias en Git; los `.ipynb` quedan ignorados.

## Levantar JupyterLab

```bash
uv run jupyter lab . --ip=127.0.0.1 --ServerApp.port=12001 --ServerApp.port_retries=0
```
