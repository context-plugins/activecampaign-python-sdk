from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_active_campaign_api_v3_fields_api import (
    FieldValueActiveCampaignApiV3FieldsApi,
    FieldValueActiveCampaignApiV3FieldsApiDict,
)


class FieldValuesRequest(SdkBaseModel):
    field_value: Optional[FieldValueActiveCampaignApiV3FieldsApi] = Field(default=UNSET, alias="fieldValue")
    use_defaults: bool = Field(default=False, alias="useDefaults")
    """If true, this will populate the missing required fields for this contact with default values"""


class FieldValuesRequestDict(TypedDict):
    field_value: NotRequired[FieldValueActiveCampaignApiV3FieldsApiDict]
    use_defaults: NotRequired[bool]
