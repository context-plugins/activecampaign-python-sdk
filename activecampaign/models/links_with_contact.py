from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksWithContact(SdkBaseModel):
    contact: Optional[str] = UNSET


class LinksWithContactDict(TypedDict):
    contact: NotRequired[str]
