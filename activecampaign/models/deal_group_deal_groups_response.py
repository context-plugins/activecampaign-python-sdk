from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_group import LinksDealGroup, LinksDealGroupDict


class DealGroupDealGroupsResponse(SdkBaseModel):
    allgroups: int = 0
    allusers: int = 0
    autoassign: int = 0
    cdate: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    deal_group_groups: Optional[list[Any]] = Field(default=UNSET, alias="dealGroupGroups")
    deal_group_users: Optional[list[str]] = Field(default=UNSET, alias="dealGroupUsers")
    id: Optional[str] = UNSET
    links: Optional[LinksDealGroup] = UNSET
    stages: Optional[list[str]] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[str] = UNSET


class DealGroupDealGroupsResponseDict(TypedDict):
    allgroups: NotRequired[int]
    allusers: NotRequired[int]
    autoassign: NotRequired[int]
    cdate: NotRequired[str]
    currency: NotRequired[str]
    deal_group_groups: NotRequired[list[Any]]
    deal_group_users: NotRequired[list[str]]
    id: NotRequired[str]
    links: NotRequired[LinksDealGroupDict]
    stages: NotRequired[list[str]]
    title: NotRequired[str]
    udate: NotRequired[str]
