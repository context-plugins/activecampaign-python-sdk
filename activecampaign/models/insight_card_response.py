from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .insight_card_metadata import InsightCardMetadata, InsightCardMetadataDict


class InsightCardResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    reseller_id: int
    resource_id: UUID
    insight: str
    run_timestamp: RFC3339DateTime
    metadata: InsightCardMetadata


class InsightCardResponseDict(TypedDict):
    reseller_id: int
    resource_id: UUID
    insight: str
    run_timestamp: RFC3339DateTime
    metadata: InsightCardMetadataDict
