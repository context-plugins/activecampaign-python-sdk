from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAm2SnapshotResponse(str, Enum):
    """Snapshot status from the external AM2 system."""

    FAILED = "failed"
    SUCCESS = "success"
    CANCELLED = "cancelled"
    IN_PROGRESS = "in_progress"

    __str__ = str.__str__


StatusAm2SnapshotResponseOrStr: TypeAlias = Annotated[
    StatusAm2SnapshotResponse | str, open_enum_validator(StatusAm2SnapshotResponse)
]
