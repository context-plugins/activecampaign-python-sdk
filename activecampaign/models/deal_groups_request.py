from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group import DealGroup, DealGroupDict


class DealGroupsRequest(SdkBaseModel):
    deal_group: Optional[DealGroup] = Field(default=UNSET, alias="dealGroup")


class DealGroupsRequestDict(TypedDict):
    deal_group: NotRequired[DealGroupDict]
