from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksTasktypeOutcomeRel(SdkBaseModel):
    tasktype: Optional[str] = UNSET
    outcome: Optional[str] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")


class LinksTasktypeOutcomeRelDict(TypedDict):
    tasktype: NotRequired[str]
    outcome: NotRequired[str]
    created_by: NotRequired[str]
