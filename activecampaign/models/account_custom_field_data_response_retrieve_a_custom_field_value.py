from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_datum_with_id import AccountCustomFieldDatumWithId, AccountCustomFieldDatumWithIdDict


class AccountCustomFieldDataResponseRetrieveACustomFieldValue(SdkBaseModel):
    account_custom_field_datum: Optional[AccountCustomFieldDatumWithId] = Field(
        default=UNSET, alias="accountCustomFieldDatum"
    )


class AccountCustomFieldDataResponseRetrieveACustomFieldValueDict(TypedDict):
    account_custom_field_datum: NotRequired[AccountCustomFieldDatumWithIdDict]
