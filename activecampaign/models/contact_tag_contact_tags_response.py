from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_tag import LinksContactTag, LinksContactTagDict


class ContactTagContactTagsResponse(SdkBaseModel):
    cdate: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksContactTag] = UNSET
    tag: Optional[str] = UNSET


class ContactTagContactTagsResponseDict(TypedDict):
    cdate: NotRequired[str]
    contact: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksContactTagDict]
    tag: NotRequired[str]
