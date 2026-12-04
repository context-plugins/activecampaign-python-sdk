from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_with_cdate import DealGroupWithCdate, DealGroupWithCdateDict
from .deal_stage_with_cdate_as_string import DealStageWithCdateAsString, DealStageWithCdateAsStringDict
from .meta_without_currencies import MetaWithoutCurrencies, MetaWithoutCurrenciesDict


class DealGroupsResponseListAllPipelines(SdkBaseModel):
    deal_groups: Optional[list[DealGroupWithCdate]] = Field(default=UNSET, alias="dealGroups")
    deal_stages: Optional[list[DealStageWithCdateAsString]] = Field(default=UNSET, alias="dealStages")
    meta: Optional[MetaWithoutCurrencies] = UNSET


class DealGroupsResponseListAllPipelinesDict(TypedDict):
    deal_groups: NotRequired[list[DealGroupWithCdateDict]]
    deal_stages: NotRequired[list[DealStageWithCdateAsStringDict]]
    meta: NotRequired[MetaWithoutCurrenciesDict]
