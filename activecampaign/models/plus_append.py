from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_contact import LinksWithContact, LinksWithContactDict


class PlusAppend(SdkBaseModel):
    contact: Optional[str] = UNSET
    last_updated_rapleaf: Optional[Any] = UNSET
    last_updated_fliptop: Optional[Any] = UNSET
    last_updated_fullcontact: Optional[Any] = UNSET
    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    memberships_facebook: Optional[str] = Field(default=UNSET, alias="membershipsFacebook")
    memberships_twitter: Optional[str] = Field(default=UNSET, alias="membershipsTwitter")
    memberships_linkedin: Optional[str] = Field(default=UNSET, alias="membershipsLinkedin")
    links: Optional[LinksWithContact] = UNSET
    id: Optional[str] = UNSET


class PlusAppendDict(TypedDict):
    contact: NotRequired[str]
    last_updated_rapleaf: NotRequired[Any]
    last_updated_fliptop: NotRequired[Any]
    last_updated_fullcontact: NotRequired[Any]
    image_url: NotRequired[str]
    memberships_facebook: NotRequired[str]
    memberships_twitter: NotRequired[str]
    memberships_linkedin: NotRequired[str]
    links: NotRequired[LinksWithContactDict]
    id: NotRequired[str]
