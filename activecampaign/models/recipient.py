from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details import Details, DetailsDict
from .enums.deliverability import DeliverabilityOrStr
from .enums.opt_out import OptOutOrStr
from .reply import Reply, ReplyDict


class Recipient(SdkBaseModel):
    id: Optional[int] = UNSET
    """Contact ID"""

    name: Optional[str] = UNSET
    phone_number: Optional[str] = Field(default=UNSET, alias="phoneNumber")
    sent_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sentDate")
    """Timestamp in CST"""

    clicks: Optional[int] = UNSET
    deliverability: Optional[DeliverabilityOrStr] = UNSET
    replies: Optional[list[Reply]] = UNSET
    opt_out: Optional[OptOutOrStr] = Field(default=UNSET, alias="optOut")
    details: Optional[Details] = UNSET


class RecipientDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    phone_number: NotRequired[str]
    sent_date: NotRequired[RFC3339DateTime]
    clicks: NotRequired[int]
    deliverability: NotRequired[DeliverabilityOrStr]
    replies: NotRequired[list[ReplyDict]]
    opt_out: NotRequired[OptOutOrStr]
    details: NotRequired[DetailsDict]
