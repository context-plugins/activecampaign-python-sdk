from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FiltersDeliverability(str, Enum):
    DELIVERIES = "deliveries"
    FAILURES = "failures"

    __str__ = str.__str__


FiltersDeliverabilityOrStr: TypeAlias = Annotated[
    FiltersDeliverability | str, open_enum_validator(FiltersDeliverability)
]
