from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaContactDealsResponse(SdkBaseModel):
    total: Optional[str] = UNSET


class MetaContactDealsResponseDict(TypedDict):
    total: NotRequired[str]
