from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CampaignsCopyResponse(SdkBaseModel):
    succeeded: int = 0
    message: Optional[str] = UNSET
    new_campaign_id: int = Field(default=0, alias="newCampaignId")


class CampaignsCopyResponseDict(TypedDict):
    succeeded: NotRequired[int]
    message: NotRequired[str]
    new_campaign_id: NotRequired[int]
