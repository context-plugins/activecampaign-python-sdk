from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_group import LinksDealGroup, LinksDealGroupDict


class DealGroupWithCdate(SdkBaseModel):
    allgroups: Optional[str] = UNSET
    allusers: Optional[str] = UNSET
    autoassign: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksDealGroup] = UNSET
    stages: Optional[list[str]] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[str] = UNSET


class DealGroupWithCdateDict(TypedDict):
    allgroups: NotRequired[str]
    allusers: NotRequired[str]
    autoassign: NotRequired[str]
    cdate: NotRequired[str]
    currency: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDealGroupDict]
    stages: NotRequired[list[str]]
    title: NotRequired[str]
    udate: NotRequired[str]
