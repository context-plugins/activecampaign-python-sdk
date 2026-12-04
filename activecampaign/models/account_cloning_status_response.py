from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_partners_child_account_snapshots_api import StatusPartnersChildAccountSnapshotsApiOrStr


class AccountCloningStatusResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    workflow_id: str
    reseller_id: int
    target_account: str
    source_account: str
    target_account_id: int
    source_account_id: int
    started_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusPartnersChildAccountSnapshotsApiOrStr
    error_message: OptionalNullable[str] = UNSET
    snapshot_id: OptionalNullable[int] = UNSET


class AccountCloningStatusResponseDict(TypedDict):
    id: UUID
    workflow_id: str
    reseller_id: int
    target_account: str
    source_account: str
    target_account_id: int
    source_account_id: int
    started_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusPartnersChildAccountSnapshotsApiOrStr
    error_message: NotRequired[str | None]
    snapshot_id: NotRequired[int | None]
