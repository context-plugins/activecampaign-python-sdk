from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_metum_account_custom_field_meta_response_list_all_custom_fields_meta import (
    AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMeta,
    AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMetaDict,
)


class AccountCustomFieldMetaResponseListAllCustomFieldsMeta(SdkBaseModel):
    account_custom_field_meta: Optional[
        list[AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMeta]
    ] = Field(default=UNSET, alias="accountCustomFieldMeta")


class AccountCustomFieldMetaResponseListAllCustomFieldsMetaDict(TypedDict):
    account_custom_field_meta: NotRequired[
        list[AccountCustomFieldMetumAccountCustomFieldMetaResponseListAllCustomFieldsMetaDict]
    ]
