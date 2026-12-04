from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_metum_account_custom_field_meta_response import (
    AccountCustomFieldMetumAccountCustomFieldMetaResponse,
    AccountCustomFieldMetumAccountCustomFieldMetaResponseDict,
)


class AccountCustomFieldMetaResponse(SdkBaseModel):
    account_custom_field_metum: Optional[AccountCustomFieldMetumAccountCustomFieldMetaResponse] = Field(
        default=UNSET, alias="accountCustomFieldMetum"
    )


class AccountCustomFieldMetaResponseDict(TypedDict):
    account_custom_field_metum: NotRequired[AccountCustomFieldMetumAccountCustomFieldMetaResponseDict]
