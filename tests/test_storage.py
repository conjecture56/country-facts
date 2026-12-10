"""Tests for Parquet persistence and DuckDB SQL querying."""

from pathlib import Path

import pandas as pd

from country_facts.storage import query_processed, read_parquet, write_parquet


def test_parquet_roundtrip_preserves_explicit_nulls(tmp_path: Path) -> None:
    df = pd.DataFrame(
        {
            "iso3": pd.Series(["ARG", "USA"], dtype="string"),
            "year": pd.Series([2023, 2023], dtype="Int64"),
            "informal_employment_pct": pd.Series([49.1, pd.NA], dtype="Float64"),
            "observation_status": pd.Series(["official", "no_official_data"], dtype="string"),
        }
    )

    target = write_parquet(df, tmp_path / "labor.parquet")
    loaded = read_parquet(target)

    assert loaded.loc[0, "informal_employment_pct"] == 49.1
    assert pd.isna(loaded.loc[1, "informal_employment_pct"])
    assert loaded.loc[1, "observation_status"] == "no_official_data"


def test_duckdb_queries_across_parquet_views(tmp_path: Path) -> None:
    economy = pd.DataFrame(
        {
            "iso3": ["ARG", "CHL", "EST"],
            "year": [2022, 2022, 2022],
            "gdp_pc_ppp": [26500.0, 30200.0, 46800.0],
        }
    )
    education = pd.DataFrame(
        {
            "iso3": ["ARG", "CHL", "EST"],
            "year": [2022, 2022, 2022],
            "pisa_math": [378.0, 412.0, 510.0],
        }
    )

    write_parquet(economy, tmp_path / "economy.parquet")
    write_parquet(education, tmp_path / "education.parquet")

    joined = query_processed(
        """
        SELECT e.iso3, e.gdp_pc_ppp, ed.pisa_math
        FROM economy AS e
        JOIN education AS ed USING (iso3, year)
        WHERE ed.pisa_math > 400
        ORDER BY ed.pisa_math DESC
        """,
        processed_dir=tmp_path,
    )

    assert list(joined["iso3"]) == ["EST", "CHL"]
