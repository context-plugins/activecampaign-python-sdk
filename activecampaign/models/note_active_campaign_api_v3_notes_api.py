from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links import Links, LinksDict
from .owner import Owner, OwnerDict


class NoteActiveCampaignApiV3NotesApi(SdkBaseModel):
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    is_draft: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    note: Optional[str] = UNSET
    links: Optional[Links] = UNSET
    id: Optional[str] = UNSET
    user: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET


class NoteActiveCampaignApiV3NotesApiDict(TypedDict):
    relid: NotRequired[str]
    reltype: NotRequired[str]
    userid: NotRequired[str]
    is_draft: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    note: NotRequired[str]
    links: NotRequired[LinksDict]
    id: NotRequired[str]
    user: NotRequired[str]
    owner: NotRequired[OwnerDict]
