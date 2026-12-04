from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_active_campaign_api_v3_tasks_api import (
    ErrorActiveCampaignApiV3TasksApi,
    ErrorActiveCampaignApiV3TasksApiDict,
)


class TasktypeOutcomeRels422ErrorCreateATaskOutcome1(SdkBaseModel):
    errors: Optional[list[ErrorActiveCampaignApiV3TasksApi]] = UNSET


class TasktypeOutcomeRels422ErrorCreateATaskOutcome1Dict(TypedDict):
    errors: NotRequired[list[ErrorActiveCampaignApiV3TasksApiDict]]
