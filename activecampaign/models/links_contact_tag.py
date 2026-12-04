from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContactTag(SdkBaseModel):
    contact: Optional[str] = UNSET
    tag: Optional[str] = UNSET


class LinksContactTagDict(TypedDict):
    contact: NotRequired[str]
    tag: NotRequired[str]
