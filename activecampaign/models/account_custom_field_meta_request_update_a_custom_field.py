from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_metum_account_custom_field_meta_request import (
    AccountCustomFieldMetumAccountCustomFieldMetaRequest,
    AccountCustomFieldMetumAccountCustomFieldMetaRequestDict,
)


class AccountCustomFieldMetaRequestUpdateACustomField(SdkBaseModel):
    account_custom_field_metum: Optional[AccountCustomFieldMetumAccountCustomFieldMetaRequest] = Field(
        default=UNSET, alias="accountCustomFieldMetum"
    )


class AccountCustomFieldMetaRequestUpdateACustomFieldDict(TypedDict):
    account_custom_field_metum: NotRequired[AccountCustomFieldMetumAccountCustomFieldMetaRequestDict]
