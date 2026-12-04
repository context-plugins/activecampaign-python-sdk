from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account_custom_field_metum import LinksAccountCustomFieldMetum, LinksAccountCustomFieldMetumDict


class AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMeta(SdkBaseModel):
    id: Optional[str] = UNSET
    field_label: Optional[str] = Field(default=UNSET, alias="fieldLabel")
    field_type: Optional[str] = Field(default=UNSET, alias="fieldType")
    field_options: Optional[Any] = Field(default=UNSET, alias="fieldOptions")
    field_default: int = Field(default=0, alias="fieldDefault")
    field_default_currency: Optional[Any] = Field(default=UNSET, alias="fieldDefaultCurrency")
    is_form_visible: int = Field(default=0, alias="isFormVisible")
    is_required: int = Field(default=0, alias="isRequired")
    display_order: int = Field(default=0, alias="displayOrder")
    personalization: Optional[str] = UNSET
    known_field_id: Optional[Any] = Field(default=UNSET, alias="knownFieldId")
    hide_field_flag: int = Field(default=0, alias="hideFieldFlag")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[LinksAccountCustomFieldMetum] = UNSET


class AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMetaDict(TypedDict):
    id: NotRequired[str]
    field_label: NotRequired[str]
    field_type: NotRequired[str]
    field_options: NotRequired[Any]
    field_default: NotRequired[int]
    field_default_currency: NotRequired[Any]
    is_form_visible: NotRequired[int]
    is_required: NotRequired[int]
    display_order: NotRequired[int]
    personalization: NotRequired[str]
    known_field_id: NotRequired[Any]
    hide_field_flag: NotRequired[int]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksAccountCustomFieldMetumDict]
