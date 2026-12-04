from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Campaign400ErrorCreateCampaign(SdkBaseModel):
    errors: Optional[list[str]] = UNSET


class Campaign400ErrorCreateCampaignDict(TypedDict):
    errors: NotRequired[list[str]]
