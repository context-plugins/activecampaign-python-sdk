from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links import Links, LinksDict
from .owner import Owner, OwnerDict


class NoteAccountsNotesResponse(SdkBaseModel):
    cdate: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[Links] = UNSET
    mdate: Optional[str] = UNSET
    note: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    user: Optional[str] = UNSET
    userid: Optional[str] = UNSET


class NoteAccountsNotesResponseDict(TypedDict):
    cdate: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDict]
    mdate: NotRequired[str]
    note: NotRequired[str]
    owner: NotRequired[OwnerDict]
    relid: NotRequired[str]
    reltype: NotRequired[str]
    user: NotRequired[str]
    userid: NotRequired[str]
