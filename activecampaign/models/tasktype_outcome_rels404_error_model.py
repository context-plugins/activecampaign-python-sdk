from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TasktypeOutcomeRels404ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class TasktypeOutcomeRels404ErrorModelDict(TypedDict):
    message: NotRequired[str]
