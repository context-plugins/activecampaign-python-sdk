from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3MessagesApi(SdkBaseModel):
    user: Optional[str] = UNSET
    hyperlinks: Optional[str] = UNSET


class LinksActiveCampaignApiV3MessagesApiDict(TypedDict):
    user: NotRequired[str]
    hyperlinks: NotRequired[str]
