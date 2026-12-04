from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_tasktype_active_campaign_api_v3_tasks_api import (
    DealTasktypeActiveCampaignApiV3TasksApi,
    DealTasktypeActiveCampaignApiV3TasksApiDict,
)


class TasktypeOutcomeRelsRequestUpdateATaskOutcome1(SdkBaseModel):
    deal_tasktype: Optional[DealTasktypeActiveCampaignApiV3TasksApi] = Field(default=UNSET, alias="dealTasktype")


class TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict(TypedDict):
    deal_tasktype: NotRequired[DealTasktypeActiveCampaignApiV3TasksApiDict]
