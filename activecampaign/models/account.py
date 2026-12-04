from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class Account(SdkBaseModel):
    name: str
    """Account's name"""

    account_url: Optional[str] = Field(default=UNSET, alias="accountUrl")
    """Account's website"""

    owner: int = 1
    """The userId of the account owner."""

    fields: Optional[list[FieldModel]] = UNSET
    """Account's custom field values ``{customFieldId: int, fieldValue: string, fieldCurrency?:string}[]``"""


class AccountDict(TypedDict):
    name: str
    account_url: NotRequired[str]
    owner: NotRequired[int]
    fields: NotRequired[list[FieldModelDict]]
