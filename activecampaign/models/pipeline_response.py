from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class PipelineResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    name: str
    sync_enabled: bool
    synced_accounts_count: int
    last_synced_at: OptionalNullable[RFC3339DateTime] = UNSET
    last_synced_status: str
    last_synced_error: OptionalNullable[str] = UNSET


class PipelineResponseDict(TypedDict):
    id: int
    name: str
    sync_enabled: bool
    synced_accounts_count: int
    last_synced_at: NotRequired[RFC3339DateTime | None]
    last_synced_status: str
    last_synced_error: NotRequired[str | None]
