from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_fields_response import FieldFieldsResponse, FieldFieldsResponseDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class FieldsResponse(SdkBaseModel):
    field_options: Optional[list[Any]] = Field(default=UNSET, alias="fieldOptions")
    field_rels: Optional[list[Any]] = Field(default=UNSET, alias="fieldRels")
    fields: Optional[list[FieldFieldsResponse]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class FieldsResponseDict(TypedDict):
    field_options: NotRequired[list[Any]]
    field_rels: NotRequired[list[Any]]
    fields: NotRequired[list[FieldFieldsResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]
