from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksWithDeal(SdkBaseModel):
    deal: Optional[str] = UNSET
    contact: Optional[str] = UNSET


class LinksWithDealDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[str]
