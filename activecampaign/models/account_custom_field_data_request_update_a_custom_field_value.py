from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_datum_account_custom_field_data_request import (
    AccountCustomFieldDatumAccountCustomFieldDataRequest,
    AccountCustomFieldDatumAccountCustomFieldDataRequestDict,
)


class AccountCustomFieldDataRequestUpdateACustomFieldValue(SdkBaseModel):
    account_custom_field_datum: Optional[AccountCustomFieldDatumAccountCustomFieldDataRequest] = Field(
        default=UNSET, alias="accountCustomFieldDatum"
    )


class AccountCustomFieldDataRequestUpdateACustomFieldValueDict(TypedDict):
    account_custom_field_datum: NotRequired[AccountCustomFieldDatumAccountCustomFieldDataRequestDict]
