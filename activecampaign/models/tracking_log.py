from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_contact import LinksWithContact, LinksWithContactDict


class TrackingLog(SdkBaseModel):
    subscriberid: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    value: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET
    hash: Optional[str] = UNSET
    links: Optional[LinksWithContact] = UNSET
    id: Optional[str] = UNSET
    contact: Optional[str] = UNSET


class TrackingLogDict(TypedDict):
    subscriberid: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
    tstamp: NotRequired[str]
    hash: NotRequired[str]
    links: NotRequired[LinksWithContactDict]
    id: NotRequired[str]
    contact: NotRequired[str]
