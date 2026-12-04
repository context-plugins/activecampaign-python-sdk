from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_bounce_logs import LinksWithBounceLogs, LinksWithBounceLogsDict


class ContactContactsResponse(SdkBaseModel):
    email: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    orgid: Optional[str] = UNSET
    links: Optional[LinksWithBounceLogs] = UNSET
    id: Optional[str] = UNSET
    organization: Optional[str] = UNSET


class ContactContactsResponseDict(TypedDict):
    email: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    orgid: NotRequired[str]
    links: NotRequired[LinksWithBounceLogsDict]
    id: NotRequired[str]
    organization: NotRequired[str]
