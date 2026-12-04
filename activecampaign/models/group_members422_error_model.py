from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_active_campaign_api_v3_fields_api import (
    ErrorActiveCampaignApiV3FieldsApi,
    ErrorActiveCampaignApiV3FieldsApiDict,
)


class GroupMembers422ErrorModel(SdkBaseModel):
    errors: Optional[list[ErrorActiveCampaignApiV3FieldsApi]] = UNSET


class GroupMembers422ErrorModelDict(TypedDict):
    errors: NotRequired[list[ErrorActiveCampaignApiV3FieldsApiDict]]
