from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipeline_sync_target_response import PipelineSyncTargetResponse, PipelineSyncTargetResponseDict


class PipelineSyncConfigResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    sync_enabled: bool
    target: PipelineSyncTargetResponse


class PipelineSyncConfigResponseDict(TypedDict):
    id: int
    sync_enabled: bool
    target: PipelineSyncTargetResponseDict
