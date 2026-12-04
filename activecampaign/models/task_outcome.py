from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_tasks_api import (
    LinksActiveCampaignApiV3TasksApi,
    LinksActiveCampaignApiV3TasksApiDict,
)


class TaskOutcome(SdkBaseModel):
    title: Optional[str] = UNSET
    sentiment: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    disabled: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3TasksApi] = UNSET
    id: Optional[str] = UNSET


class TaskOutcomeDict(TypedDict):
    title: NotRequired[str]
    sentiment: NotRequired[str]
    created_by: NotRequired[str]
    disabled: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3TasksApiDict]
    id: NotRequired[str]
