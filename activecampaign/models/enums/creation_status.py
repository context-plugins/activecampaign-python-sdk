from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreationStatus(str, Enum):
    """Internal snapshot creation status stored in our system. Possible values from CreateSnapshotStatusEnum. Fallbacks
    to "unknown" when no status is found."""

    FAILED = "failed"
    SUCCESS = "success"
    CANCELLED = "cancelled"
    IN_PROGRESS = "in_progress"
    INITIALIZED = "initialized"
    UNKNOWN = "unknown"

    __str__ = str.__str__


CreationStatusOrStr: TypeAlias = Annotated[CreationStatus | str, open_enum_validator(CreationStatus)]
