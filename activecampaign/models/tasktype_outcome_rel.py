from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_tasktype_outcome_rel import LinksTasktypeOutcomeRel, LinksTasktypeOutcomeRelDict


class TasktypeOutcomeRel(SdkBaseModel):
    tasktype_id: Optional[str] = UNSET
    outcome_id: Optional[str] = UNSET
    display_order: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    created_utc_timestamp: Optional[str] = UNSET
    updated_by: Optional[Any] = UNSET
    updated_utc_timestamp: Optional[str] = UNSET
    links: Optional[LinksTasktypeOutcomeRel] = UNSET
    id: Optional[str] = UNSET
    tasktype: Optional[str] = UNSET
    outcome: Optional[str] = UNSET
    created_by2: Optional[str] = Field(default=UNSET, alias="createdBy")


class TasktypeOutcomeRelDict(TypedDict):
    tasktype_id: NotRequired[str]
    outcome_id: NotRequired[str]
    display_order: NotRequired[str]
    created_by: NotRequired[str]
    created_utc_timestamp: NotRequired[str]
    updated_by: NotRequired[Any]
    updated_utc_timestamp: NotRequired[str]
    links: NotRequired[LinksTasktypeOutcomeRelDict]
    id: NotRequired[str]
    tasktype: NotRequired[str]
    outcome: NotRequired[str]
    created_by2: NotRequired[str]
