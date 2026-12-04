from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_note import LinksNote, LinksNoteDict
from .owner import Owner, OwnerDict


class NoteDealsNotesResponse(SdkBaseModel):
    cdate: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksNote] = UNSET
    mdate: Optional[str] = UNSET
    note: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    user: Optional[str] = UNSET
    userid: Optional[str] = UNSET


class NoteDealsNotesResponseDict(TypedDict):
    cdate: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksNoteDict]
    mdate: NotRequired[str]
    note: NotRequired[str]
    owner: NotRequired[OwnerDict]
    relid: NotRequired[str]
    reltype: NotRequired[str]
    user: NotRequired[str]
    userid: NotRequired[str]
