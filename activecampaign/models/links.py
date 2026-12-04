from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Links(SdkBaseModel):
    activities: Optional[str] = UNSET
    mentions: Optional[str] = UNSET
    notes: Optional[str] = UNSET
    owner: Optional[str] = UNSET
    user: Optional[str] = UNSET


class LinksDict(TypedDict):
    activities: NotRequired[str]
    mentions: NotRequired[str]
    notes: NotRequired[str]
    owner: NotRequired[str]
    user: NotRequired[str]
