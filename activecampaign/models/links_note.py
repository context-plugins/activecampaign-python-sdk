from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksNote(SdkBaseModel):
    activities: Optional[str] = UNSET
    user: Optional[str] = UNSET
    mentions: Optional[str] = UNSET
    notes: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class LinksNoteDict(TypedDict):
    activities: NotRequired[str]
    user: NotRequired[str]
    mentions: NotRequired[str]
    notes: NotRequired[str]
    owner: NotRequired[str]
