from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_custom_field_datum_account_custom_field_data_response import (
    AccountCustomFieldDatumAccountCustomFieldDataResponse,
    AccountCustomFieldDatumAccountCustomFieldDataResponseDict,
)


class AccountCustomFieldDataResponseListAllCustomFieldValues2(SdkBaseModel):
    account_custom_field_data: Optional[list[AccountCustomFieldDatumAccountCustomFieldDataResponse]] = Field(
        default=UNSET, alias="accountCustomFieldData"
    )


class AccountCustomFieldDataResponseListAllCustomFieldValues2Dict(TypedDict):
    account_custom_field_data: NotRequired[list[AccountCustomFieldDatumAccountCustomFieldDataResponseDict]]
