from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_state_metadata_insight_card_request import (
    UpdateStateMetadataInsightCardRequest,
    UpdateStateMetadataInsightCardRequestDict,
)


class UpdateStateInsightCardRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    insight: str
    metadata: UpdateStateMetadataInsightCardRequest


class UpdateStateInsightCardRequestDict(TypedDict):
    insight: str
    metadata: UpdateStateMetadataInsightCardRequestDict
