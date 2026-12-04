from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_custom_objects_api import (
    MetaActiveCampaignApiV3CustomObjectsApi,
    MetaActiveCampaignApiV3CustomObjectsApiDict,
)
from .schema import Schema, SchemaDict


class CustomObjectsSchemasResponse(SdkBaseModel):
    schemas: Optional[list[Schema]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3CustomObjectsApi] = UNSET


class CustomObjectsSchemasResponseDict(TypedDict):
    schemas: NotRequired[list[SchemaDict]]
    meta: NotRequired[MetaActiveCampaignApiV3CustomObjectsApiDict]
