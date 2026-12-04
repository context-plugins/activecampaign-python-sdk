from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_criteria_do import AdditionalCriteriaDo, AdditionalCriteriaDoDict
from .enums.type_segments_match_all_api import TypeSegmentsMatchAllApiOrStr


class AdditionalCriteriaElementDo(SdkBaseModel):
    attributes: Optional[AdditionalCriteriaDo] = UNSET
    type_: Optional[TypeSegmentsMatchAllApiOrStr] = Field(default=UNSET, alias="type")


class AdditionalCriteriaElementDoDict(TypedDict):
    attributes: NotRequired[AdditionalCriteriaDoDict]
    type_: NotRequired[TypeSegmentsMatchAllApiOrStr]
