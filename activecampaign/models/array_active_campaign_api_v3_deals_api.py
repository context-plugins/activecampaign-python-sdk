from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ArrayActiveCampaignApiV3DealsApi(SdkBaseModel):
    deal_id: int = Field(alias="dealId")
    """The ID of the deal this field value relates to"""

    custom_field_id: int = Field(alias="customFieldId")
    """The ID of the custom field metum this field value relates to"""

    field_value: str = Field(alias="fieldValue")
    """Values for the field. (For currency field only, this needs to be in cents: eg, 10050 = 100.5)"""

    field_currency: Optional[str] = Field(default=UNSET, alias="fieldCurrency")
    """Currency code for the money value"""


class ArrayActiveCampaignApiV3DealsApiDict(TypedDict):
    deal_id: int
    custom_field_id: int
    field_value: str
    field_currency: NotRequired[str]
