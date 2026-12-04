from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3FormsApi(SdkBaseModel):
    address: Optional[str] = UNSET


class LinksActiveCampaignApiV3FormsApiDict(TypedDict):
    address: NotRequired[str]
