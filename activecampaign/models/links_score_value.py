from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksScoreValue(SdkBaseModel):
    score: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    deal: Optional[str] = UNSET


class LinksScoreValueDict(TypedDict):
    score: NotRequired[str]
    contact: NotRequired[str]
    deal: NotRequired[str]
