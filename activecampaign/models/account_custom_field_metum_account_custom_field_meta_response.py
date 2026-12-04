from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account_custom_field_metum import LinksAccountCustomFieldMetum, LinksAccountCustomFieldMetumDict


class AccountCustomFieldMetumAccountCustomFieldMetaResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    field_label: Optional[str] = Field(default=UNSET, alias="fieldLabel")
    field_type: Optional[str] = Field(default=UNSET, alias="fieldType")
    field_options: Optional[Any] = Field(default=UNSET, alias="fieldOptions")
    field_default: Optional[str] = Field(default=UNSET, alias="fieldDefault")
    is_form_visible: int = Field(default=0, alias="isFormVisible")
    is_required: int = Field(default=0, alias="isRequired")
    display_order: int = Field(default=0, alias="displayOrder")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[LinksAccountCustomFieldMetum] = UNSET


class AccountCustomFieldMetumAccountCustomFieldMetaResponseDict(TypedDict):
    id: NotRequired[str]
    field_label: NotRequired[str]
    field_type: NotRequired[str]
    field_options: NotRequired[Any]
    field_default: NotRequired[str]
    is_form_visible: NotRequired[int]
    is_required: NotRequired[int]
    display_order: NotRequired[int]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksAccountCustomFieldMetumDict]
