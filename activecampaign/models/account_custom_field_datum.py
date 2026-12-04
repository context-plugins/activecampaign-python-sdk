from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class AccountCustomFieldDatum(SdkBaseModel):
    customer_account_id: int = Field(alias="customerAccountId")
    """The ID of the account this field value relates to"""

    custom_field_id: int = Field(alias="customFieldId")
    """The ID of the custom field metum this field value relates to"""

    field_value: str = Field(alias="fieldValue")
    """Values for the field. (For ``currency`` field only, this needs to be in cents: eg, 10050 = 100.5)"""

    field_currency: str = Field(default="Default Currency for Field", alias="fieldCurrency")
    """Currency code for the money value"""


class AccountCustomFieldDatumDict(TypedDict):
    customer_account_id: int
    custom_field_id: int
    field_value: str
    field_currency: NotRequired[str]
