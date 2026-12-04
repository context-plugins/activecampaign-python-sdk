from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_datum import AccountCustomFieldDatum, AccountCustomFieldDatumDict


class AccountCustomFieldDataRequest(SdkBaseModel):
    account_custom_field_datum: Optional[AccountCustomFieldDatum] = Field(
        default=UNSET, alias="accountCustomFieldDatum"
    )


class AccountCustomFieldDataRequestDict(TypedDict):
    account_custom_field_datum: NotRequired[AccountCustomFieldDatumDict]
