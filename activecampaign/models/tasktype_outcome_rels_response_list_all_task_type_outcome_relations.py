from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .tasktype_outcome_rel import TasktypeOutcomeRel, TasktypeOutcomeRelDict


class TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations(SdkBaseModel):
    tasktype_outcome_rels: Optional[list[TasktypeOutcomeRel]] = Field(default=UNSET, alias="tasktypeOutcomeRels")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelationsDict(TypedDict):
    tasktype_outcome_rels: NotRequired[list[TasktypeOutcomeRelDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
