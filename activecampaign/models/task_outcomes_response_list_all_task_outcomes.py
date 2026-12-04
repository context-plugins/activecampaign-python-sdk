from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .task_outcome_task_outcomes_response import TaskOutcomeTaskOutcomesResponse, TaskOutcomeTaskOutcomesResponseDict


class TaskOutcomesResponseListAllTaskOutcomes(SdkBaseModel):
    task_outcomes: Optional[list[TaskOutcomeTaskOutcomesResponse]] = Field(default=UNSET, alias="taskOutcomes")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class TaskOutcomesResponseListAllTaskOutcomesDict(TypedDict):
    task_outcomes: NotRequired[list[TaskOutcomeTaskOutcomesResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
