from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_tasktype import DealTasktype, DealTasktypeDict


class DealTasktypesRequest(SdkBaseModel):
    deal_tasktype: Optional[DealTasktype] = Field(default=UNSET, alias="dealTasktype")


class DealTasktypesRequestDict(TypedDict):
    deal_tasktype: NotRequired[DealTasktypeDict]
