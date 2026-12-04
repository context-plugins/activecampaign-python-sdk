from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links import Links, LinksDict
from .owner_note import OwnerNote, OwnerNoteDict


class NoteNotesResponse(SdkBaseModel):
    note: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    relid: int = 0
    userid: Optional[str] = UNSET
    links: Optional[Links] = UNSET
    owner: Optional[OwnerNote] = UNSET
    id: Optional[str] = UNSET
    user: Optional[str] = UNSET


class NoteNotesResponseDict(TypedDict):
    note: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    reltype: NotRequired[str]
    relid: NotRequired[int]
    userid: NotRequired[str]
    links: NotRequired[LinksDict]
    owner: NotRequired[OwnerNoteDict]
    id: NotRequired[str]
    user: NotRequired[str]
