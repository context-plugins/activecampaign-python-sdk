from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_field_values_response import FieldValueFieldValuesResponse, FieldValueFieldValuesResponseDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class FieldValuesResponseListAllCustomFieldValues(SdkBaseModel):
    field_values: Optional[list[FieldValueFieldValuesResponse]] = Field(default=UNSET, alias="fieldValues")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class FieldValuesResponseListAllCustomFieldValuesDict(TypedDict):
    field_values: NotRequired[list[FieldValueFieldValuesResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
