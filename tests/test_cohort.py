"""Tests for the initial 11-country study cohort."""

import pytest

from country_facts.cohort import COHORT, COHORT_ISO3, get_country


def test_cohort_counts_and_groups() -> None:
    assert len(COHORT) == 11
    assert len(set(COHORT_ISO3)) == 11

    americas = [c.iso3 for c in COHORT if c.group == "americas"]
    reference = [c.iso3 for c in COHORT if c.group == "reference"]

    assert americas == ["ARG", "BRA", "CHL", "COL", "MEX", "USA"]
    assert reference == ["KOR", "ESP", "EST", "FRA", "POL"]


def test_federal_countries_flagged_for_fiscal_consolidation() -> None:
    federals = {c.iso3 for c in COHORT if c.is_federal}
    assert federals == {"ARG", "BRA", "MEX", "USA"}


def test_get_country_case_insensitive_and_unknown() -> None:
    arg = get_country("arg")
    assert arg.iso3 == "ARG"
    assert arg.iso2 == "AR"

    with pytest.raises(KeyError):
        get_country("URY")
