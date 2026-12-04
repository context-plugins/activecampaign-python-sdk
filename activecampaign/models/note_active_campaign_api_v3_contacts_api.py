from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_note import LinksNote, LinksNoteDict
from .owner import Owner, OwnerDict


class NoteActiveCampaignApiV3ContactsApi(SdkBaseModel):
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    is_draft: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    note: Optional[str] = UNSET
    links: Optional[LinksNote] = UNSET
    id: Optional[str] = UNSET
    user: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET


class NoteActiveCampaignApiV3ContactsApiDict(TypedDict):
    relid: NotRequired[str]
    reltype: NotRequired[str]
    userid: NotRequired[str]
    is_draft: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    note: NotRequired[str]
    links: NotRequired[LinksNoteDict]
    id: NotRequired[str]
    user: NotRequired[str]
    owner: NotRequired[OwnerDict]
