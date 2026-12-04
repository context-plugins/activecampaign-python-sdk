from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_metum import AccountCustomFieldMetum, AccountCustomFieldMetumDict


class AccountCustomFieldMetaRequest(SdkBaseModel):
    account_custom_field_metum: Optional[AccountCustomFieldMetum] = Field(
        default=UNSET, alias="accountCustomFieldMetum"
    )


class AccountCustomFieldMetaRequestDict(TypedDict):
    account_custom_field_metum: NotRequired[AccountCustomFieldMetumDict]
