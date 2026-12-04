from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_active_campaign_api_v3_tasks_api import (
    ErrorActiveCampaignApiV3TasksApi,
    ErrorActiveCampaignApiV3TasksApiDict,
)


class TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrors(SdkBaseModel):
    errors: Optional[list[ErrorActiveCampaignApiV3TasksApi]] = UNSET


class TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrorsDict(TypedDict):
    errors: NotRequired[list[ErrorActiveCampaignApiV3TasksApiDict]]
