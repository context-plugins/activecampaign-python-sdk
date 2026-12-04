from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_custom_objects_api import (
    MetaActiveCampaignApiV3CustomObjectsApi,
    MetaActiveCampaignApiV3CustomObjectsApiDict,
)
from .record import Record, RecordDict


class CustomObjectsRecordsResponse(SdkBaseModel):
    records: Optional[list[Record]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3CustomObjectsApi] = UNSET


class CustomObjectsRecordsResponseDict(TypedDict):
    records: NotRequired[list[RecordDict]]
    meta: NotRequired[MetaActiveCampaignApiV3CustomObjectsApiDict]
