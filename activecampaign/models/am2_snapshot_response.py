from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.creation_status import CreationStatusOrStr
from .enums.status_am2_snapshot_response import StatusAm2SnapshotResponseOrStr


class Am2SnapshotResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    source_account_id: int
    status: StatusAm2SnapshotResponseOrStr
    """Snapshot status from the external AM2 system."""

    creation_status: OptionalNullable[CreationStatusOrStr] = UNSET
    """Internal snapshot creation status stored in our system. Possible values from CreateSnapshotStatusEnum. Fallbacks
    to "unknown" when no status is found."""

    name: str
    created_at: RFC3339DateTime
    """When the snapshot was created. ISO 8601 date-time format (e.g. 2024-01-01T00:00:00+00:00)."""

    completed_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When the snapshot was completed. ISO 8601 date-time format (e.g. 2024-01-01T00:00:00+00:00). Null when not yet
    completed."""


class Am2SnapshotResponseDict(TypedDict):
    id: int
    source_account_id: int
    status: StatusAm2SnapshotResponseOrStr
    creation_status: NotRequired[CreationStatusOrStr | None]
    name: str
    created_at: RFC3339DateTime
    completed_at: NotRequired[RFC3339DateTime | None]
