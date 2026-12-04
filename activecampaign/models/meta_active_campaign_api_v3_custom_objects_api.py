from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class MetaActiveCampaignApiV3CustomObjectsApi(SdkBaseModel):
    total: int = 0
    count: int = 0
    limit: int = 0
    offset: int = 0


class MetaActiveCampaignApiV3CustomObjectsApiDict(TypedDict):
    total: NotRequired[int]
    count: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
