from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TasktypeOutcomeRels404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class TasktypeOutcomeRels404ErrorDict(TypedDict):
    message: NotRequired[str]
