from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_deal_group_get_inaccessible_deal_groups_response import (
    DealGroupDealGroupGetInaccessibleDealGroupsResponse,
    DealGroupDealGroupGetInaccessibleDealGroupsResponseDict,
)


class DealGroupGetInaccessibleDealGroupsResponse(SdkBaseModel):
    deal_groups: Optional[list[DealGroupDealGroupGetInaccessibleDealGroupsResponse]] = Field(
        default=UNSET, alias="dealGroups"
    )


class DealGroupGetInaccessibleDealGroupsResponseDict(TypedDict):
    deal_groups: NotRequired[list[DealGroupDealGroupGetInaccessibleDealGroupsResponseDict]]
