from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_tasktype_deal_tasktypes_response_list_all_deal_task_types import (
    DealTasktypeDealTasktypesResponseListAllDealTaskTypes,
    DealTasktypeDealTasktypesResponseListAllDealTaskTypesDict,
)
from .meta_without_currencies import MetaWithoutCurrencies, MetaWithoutCurrenciesDict


class DealTasktypesResponseListAllDealTaskTypes(SdkBaseModel):
    deal_tasktypes: Optional[list[DealTasktypeDealTasktypesResponseListAllDealTaskTypes]] = Field(
        default=UNSET, alias="dealTasktypes"
    )
    meta: Optional[MetaWithoutCurrencies] = UNSET


class DealTasktypesResponseListAllDealTaskTypesDict(TypedDict):
    deal_tasktypes: NotRequired[list[DealTasktypeDealTasktypesResponseListAllDealTaskTypesDict]]
    meta: NotRequired[MetaWithoutCurrenciesDict]
