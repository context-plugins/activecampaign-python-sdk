from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class InsightCardMetadata(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt: str
    title: str
    summary: str
    used: OptionalNullable[RFC3339DateTime] = UNSET
    insight_card_type: str
    insight_card_label: str


class InsightCardMetadataDict(TypedDict):
    prompt: str
    title: str
    summary: str
    used: NotRequired[RFC3339DateTime | None]
    insight_card_type: str
    insight_card_label: str
