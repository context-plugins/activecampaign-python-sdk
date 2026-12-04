from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_tasks_api import (
    LinksActiveCampaignApiV3TasksApi,
    LinksActiveCampaignApiV3TasksApiDict,
)


class TaskOutcomeTaskOutcomesResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    sentiment: Optional[str] = UNSET
    disabled: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    updated_by: Optional[str] = UNSET
    created_utc_timestamp: Optional[str] = UNSET
    updated_utc_timestamp: Optional[str] = UNSET
    deal_tasktype_ids: Optional[list[Any]] = Field(default=UNSET, alias="dealTasktype_ids")
    links: Optional[LinksActiveCampaignApiV3TasksApi] = UNSET
    id: Optional[str] = UNSET


class TaskOutcomeTaskOutcomesResponseDict(TypedDict):
    title: NotRequired[str]
    sentiment: NotRequired[str]
    disabled: NotRequired[str]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
    created_utc_timestamp: NotRequired[str]
    updated_utc_timestamp: NotRequired[str]
    deal_tasktype_ids: NotRequired[list[Any]]
    links: NotRequired[LinksActiveCampaignApiV3TasksApiDict]
    id: NotRequired[str]
