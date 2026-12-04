from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account_custom_field_datum import LinksAccountCustomFieldDatum, LinksAccountCustomFieldDatumDict


class AccountCustomFieldDatumAccountCustomFieldDataResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    account_custom_field_metum_id: int = Field(default=0, alias="accountCustomFieldMetumId")
    account_id: int = Field(default=0, alias="accountId")
    custom_field_id: int = Field(default=0, alias="customFieldId")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    links: Optional[LinksAccountCustomFieldDatum] = UNSET


class AccountCustomFieldDatumAccountCustomFieldDataResponseDict(TypedDict):
    id: NotRequired[str]
    account_custom_field_metum_id: NotRequired[int]
    account_id: NotRequired[int]
    custom_field_id: NotRequired[int]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    field_value: NotRequired[str]
    links: NotRequired[LinksAccountCustomFieldDatumDict]
