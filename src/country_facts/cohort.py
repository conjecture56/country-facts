"""Initial 11-country study cohort and documented methodological metadata."""

from dataclasses import dataclass
from typing import Literal

CohortGroup = Literal["americas", "reference"]


@dataclass(frozen=True, slots=True)
class Country:
    """Metadata for a jurisdiction in the study cohort."""

    iso3: str
    iso2: str
    name_es: str
    group: CohortGroup
    is_federal: bool


COHORT: tuple[Country, ...] = (
    # América (6)
    Country("ARG", "AR", "Argentina", "americas", is_federal=True),
    Country("BRA", "BR", "Brasil", "americas", is_federal=True),
    Country("CHL", "CL", "Chile", "americas", is_federal=False),
    Country("COL", "CO", "Colombia", "americas", is_federal=False),
    Country("MEX", "MX", "México", "americas", is_federal=True),
    Country("USA", "US", "Estados Unidos", "americas", is_federal=True),
    # Referentes comparativos (5)
    Country("KOR", "KR", "Corea del Sur", "reference", is_federal=False),
    Country("ESP", "ES", "España", "reference", is_federal=False),
    Country("EST", "EE", "Estonia", "reference", is_federal=False),
    Country("FRA", "FR", "Francia", "reference", is_federal=False),
    Country("POL", "PL", "Polonia", "reference", is_federal=False),
)

COHORT_BY_ISO3: dict[str, Country] = {country.iso3: country for country in COHORT}
COHORT_ISO3: tuple[str, ...] = tuple(COHORT_BY_ISO3.keys())


def get_country(iso3: str) -> Country:
    """Return cohort metadata for an ISO-3 country code (case-insensitive)."""
    code = iso3.strip().upper()
    if code not in COHORT_BY_ISO3:
        raise KeyError(f"Country '{iso3}' is not part of the study cohort.")
    return COHORT_BY_ISO3[code]
