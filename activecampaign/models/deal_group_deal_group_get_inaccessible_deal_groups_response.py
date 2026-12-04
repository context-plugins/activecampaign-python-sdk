from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_group_deal_group_get_inaccessible_deal_groups_response import (
    LinksDealGroupDealGroupGetInaccessibleDealGroupsResponse,
    LinksDealGroupDealGroupGetInaccessibleDealGroupsResponseDict,
)


class DealGroupDealGroupGetInaccessibleDealGroupsResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    autoassign: Optional[str] = UNSET
    allusers: Optional[str] = UNSET
    allgroups: Optional[str] = UNSET
    win_probability_initialize_date: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksDealGroupDealGroupGetInaccessibleDealGroupsResponse] = UNSET
    id: Optional[str] = UNSET


class DealGroupDealGroupGetInaccessibleDealGroupsResponseDict(TypedDict):
    title: NotRequired[str]
    currency: NotRequired[str]
    autoassign: NotRequired[str]
    allusers: NotRequired[str]
    allgroups: NotRequired[str]
    win_probability_initialize_date: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksDealGroupDealGroupGetInaccessibleDealGroupsResponseDict]
    id: NotRequired[str]
