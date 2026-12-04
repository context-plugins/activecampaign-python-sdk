from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_task import DealTask, DealTaskDict


class DealTasksRequest(SdkBaseModel):
    deal_task: Optional[DealTask] = Field(default=UNSET, alias="dealTask")


class DealTasksRequestDict(TypedDict):
    deal_task: NotRequired[DealTaskDict]
