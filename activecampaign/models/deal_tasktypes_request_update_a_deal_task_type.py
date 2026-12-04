from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_tasktype_deal_tasktypes_request import DealTasktypeDealTasktypesRequest, DealTasktypeDealTasktypesRequestDict


class DealTasktypesRequestUpdateADealTaskType(SdkBaseModel):
    deal_tasktype: Optional[DealTasktypeDealTasktypesRequest] = Field(default=UNSET, alias="dealTasktype")


class DealTasktypesRequestUpdateADealTaskTypeDict(TypedDict):
    deal_tasktype: NotRequired[DealTasktypeDealTasktypesRequestDict]
