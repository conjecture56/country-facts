"""Parquet persistence and in-memory DuckDB query utilities."""

import re
from pathlib import Path
from typing import Literal

import duckdb
import pandas as pd

from country_facts.paths import PROCESSED_DATA_DIR

_VALID_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
DtypeBackend = Literal["numpy_nullable", "pyarrow"]


def write_parquet(df: pd.DataFrame, path: Path) -> Path:
    """Write a DataFrame to Parquet ensuring parent directories exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, engine="pyarrow", index=False)
    return path


def read_parquet(
    path: Path,
    *,
    dtype_backend: DtypeBackend = "numpy_nullable",
) -> pd.DataFrame:
    """Read a Parquet dataset preserving nullable column types."""
    return pd.read_parquet(path, engine="pyarrow", dtype_backend=dtype_backend)


def connect_duckdb(processed_dir: Path = PROCESSED_DATA_DIR) -> duckdb.DuckDBPyConnection:
    """Open an in-memory DuckDB connection with views for each processed Parquet table."""
    conn = duckdb.connect(":memory:")
    if processed_dir.exists():
        for parquet_file in sorted(processed_dir.glob("*.parquet")):
            view_name = parquet_file.stem
            if not _VALID_IDENTIFIER.match(view_name):
                continue
            escaped_path = str(parquet_file.resolve()).replace("'", "''")
            conn.execute(
                f"CREATE OR REPLACE VIEW {view_name} AS "
                f"SELECT * FROM read_parquet('{escaped_path}')"
            )
    return conn


def query_processed(sql: str, *, processed_dir: Path = PROCESSED_DATA_DIR) -> pd.DataFrame:
    """Execute a SQL query against processed Parquet views and return a DataFrame."""
    with connect_duckdb(processed_dir=processed_dir) as conn:
        return conn.execute(sql).df()
