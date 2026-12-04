from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealTaskDealTasktypesDealTasksRequest(SdkBaseModel):
    deal_tasktype: Optional[str] = Field(default=UNSET, alias="dealTasktype")
    """Deal task type's id to move deal tasks to"""


class DealTaskDealTasktypesDealTasksRequestDict(TypedDict):
    deal_tasktype: NotRequired[str]
