from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3EcommerceApi(SdkBaseModel):
    connection: Optional[str] = UNSET
    orders: Optional[str] = UNSET


class LinksActiveCampaignApiV3EcommerceApiDict(TypedDict):
    connection: NotRequired[str]
    orders: NotRequired[str]
