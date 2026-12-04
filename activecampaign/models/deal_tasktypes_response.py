from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_tasktype_deal_tasktypes_response import (
    DealTasktypeDealTasktypesResponse,
    DealTasktypeDealTasktypesResponseDict,
)


class DealTasktypesResponse(SdkBaseModel):
    deal_tasktype: Optional[DealTasktypeDealTasktypesResponse] = Field(default=UNSET, alias="dealTasktype")


class DealTasktypesResponseDict(TypedDict):
    deal_tasktype: NotRequired[DealTasktypeDealTasktypesResponseDict]
