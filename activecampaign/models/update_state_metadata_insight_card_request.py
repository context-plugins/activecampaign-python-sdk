from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateStateMetadataInsightCardRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    conversation_id: UUID


class UpdateStateMetadataInsightCardRequestDict(TypedDict):
    conversation_id: UUID
