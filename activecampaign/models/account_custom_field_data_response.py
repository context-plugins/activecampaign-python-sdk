from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_datum_account_custom_field_data_response import (
    AccountCustomFieldDatumAccountCustomFieldDataResponse,
    AccountCustomFieldDatumAccountCustomFieldDataResponseDict,
)


class AccountCustomFieldDataResponse(SdkBaseModel):
    account_custom_field_datum: Optional[AccountCustomFieldDatumAccountCustomFieldDataResponse] = Field(
        default=UNSET, alias="accountCustomFieldDatum"
    )


class AccountCustomFieldDataResponseDict(TypedDict):
    account_custom_field_datum: NotRequired[AccountCustomFieldDatumAccountCustomFieldDataResponseDict]
