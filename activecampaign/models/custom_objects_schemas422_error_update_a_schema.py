from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_active_campaign_api_v3_custom_objects_api import (
    ErrorActiveCampaignApiV3CustomObjectsApi,
    ErrorActiveCampaignApiV3CustomObjectsApiDict,
)


class CustomObjectsSchemas422ErrorUpdateASchema(SdkBaseModel):
    errors: Optional[list[ErrorActiveCampaignApiV3CustomObjectsApi]] = UNSET


class CustomObjectsSchemas422ErrorUpdateASchemaDict(TypedDict):
    errors: NotRequired[list[ErrorActiveCampaignApiV3CustomObjectsApiDict]]
