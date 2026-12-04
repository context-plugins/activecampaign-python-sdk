from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3OtherApi(SdkBaseModel):
    customers: Optional[str] = UNSET


class LinksActiveCampaignApiV3OtherApiDict(TypedDict):
    customers: NotRequired[str]
