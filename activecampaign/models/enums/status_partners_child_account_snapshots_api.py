from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPartnersChildAccountSnapshotsApi(str, Enum):
    FAILED = "failed"
    SUCCESS = "success"
    CANCELLED = "cancelled"
    IN_PROGRESS = "in_progress"

    __str__ = str.__str__


StatusPartnersChildAccountSnapshotsApiOrStr: TypeAlias = Annotated[
    StatusPartnersChildAccountSnapshotsApi | str, open_enum_validator(StatusPartnersChildAccountSnapshotsApi)
]
