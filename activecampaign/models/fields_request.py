from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_active_campaign_api_v3_fields_api import (
    FieldActiveCampaignApiV3FieldsApi,
    FieldActiveCampaignApiV3FieldsApiDict,
)


class FieldsRequest(SdkBaseModel):
    field: Optional[FieldActiveCampaignApiV3FieldsApi] = UNSET


class FieldsRequestDict(TypedDict):
    field: NotRequired[FieldActiveCampaignApiV3FieldsApiDict]
