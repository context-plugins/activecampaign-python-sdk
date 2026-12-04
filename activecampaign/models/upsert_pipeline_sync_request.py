from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .upsert_pipeline_sync_target_request import UpsertPipelineSyncTargetRequest, UpsertPipelineSyncTargetRequestDict


class UpsertPipelineSyncRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    sync_enabled: bool | None
    target: OptionalNullable[UpsertPipelineSyncTargetRequest] = UNSET


class UpsertPipelineSyncRequestDict(TypedDict):
    sync_enabled: bool | None
    target: NotRequired[UpsertPipelineSyncTargetRequestDict | None]
