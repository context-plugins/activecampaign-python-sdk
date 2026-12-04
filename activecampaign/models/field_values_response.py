from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_active_campaign_api_v3_fields_api import (
    ContactActiveCampaignApiV3FieldsApi,
    ContactActiveCampaignApiV3FieldsApiDict,
)
from .field_value_with_cdate import FieldValueWithCdate, FieldValueWithCdateDict


class FieldValuesResponse(SdkBaseModel):
    contacts: Optional[list[ContactActiveCampaignApiV3FieldsApi]] = UNSET
    field_value: Optional[FieldValueWithCdate] = Field(default=UNSET, alias="fieldValue")


class FieldValuesResponseDict(TypedDict):
    contacts: NotRequired[list[ContactActiveCampaignApiV3FieldsApiDict]]
    field_value: NotRequired[FieldValueWithCdateDict]
