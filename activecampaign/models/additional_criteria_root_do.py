from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_criteria_element_do import AdditionalCriteriaElementDo, AdditionalCriteriaElementDoDict


class AdditionalCriteriaRootDo(SdkBaseModel):
    data: Optional[AdditionalCriteriaElementDo] = UNSET


class AdditionalCriteriaRootDoDict(TypedDict):
    data: NotRequired[AdditionalCriteriaElementDoDict]
