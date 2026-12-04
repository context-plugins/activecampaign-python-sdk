from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class AccountAccountsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Account's name"""

    account_url: Optional[str] = Field(default=UNSET, alias="accountUrl")
    """Account's website"""

    fields: Optional[list[FieldModel]] = UNSET
    """Account's custom field values ``{customFieldId: int, fieldValue: string, fieldCurrency?:string}[]``"""

    owner: int = 1
    """The userId of the Account owner."""


class AccountAccountsRequestDict(TypedDict):
    name: NotRequired[str]
    account_url: NotRequired[str]
    fields: NotRequired[list[FieldModelDict]]
    owner: NotRequired[int]
