from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class DealDealsRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Deal's title."""

    description: Optional[str] = UNSET
    """Deal's description"""

    account: Optional[str] = UNSET
    """Deal's account id"""

    contact: Optional[str] = UNSET
    """Deal's primary contact id."""

    value: Optional[int] = UNSET
    """Deal's value in cents. (i.e. $456.78 => 45678). Must be greater than or equal to zero."""

    currency: Optional[str] = UNSET
    """Deal's currency in 3-digit ISO format, lowercased."""

    group: Optional[str] = UNSET
    """Deal's pipeline id. Deal's stage or ``deal.stage`` should belong to ``deal.group``."""

    stage: str = "0"
    """Deal's stage id. ``deal.stage`` should belong to Deal's pipeline or ``deal.group``."""

    owner: Optional[str] = UNSET
    """Deal's owner id."""

    percent: Optional[int] = UNSET
    """Deal's percentage."""

    status: int = 0
    """Deal's status (0="open", 1="won", or 2="lost")"""

    fields: Optional[list[FieldModel]] = UNSET
    """Deal's custom field values ``{customFieldId: string, fieldValue: string, fieldCurrency?:string}[]``"""


class DealDealsRequestDict(TypedDict):
    title: NotRequired[str]
    description: NotRequired[str]
    account: NotRequired[str]
    contact: NotRequired[str]
    value: NotRequired[int]
    currency: NotRequired[str]
    group: NotRequired[str]
    stage: NotRequired[str]
    owner: NotRequired[str]
    percent: NotRequired[int]
    status: NotRequired[int]
    fields: NotRequired[list[FieldModelDict]]
