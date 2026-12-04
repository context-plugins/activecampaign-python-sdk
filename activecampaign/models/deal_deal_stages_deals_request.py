from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealDealStagesDealsRequest(SdkBaseModel):
    stage: Optional[str] = UNSET
    """Target deal stage's id to move deals to"""


class DealDealStagesDealsRequestDict(TypedDict):
    stage: NotRequired[str]
