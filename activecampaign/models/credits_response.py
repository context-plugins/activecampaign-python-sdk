from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sms_credits import SmsCredits, SmsCreditsDict


class CreditsResponse(SdkBaseModel):
    sms_credits: Optional[SmsCredits] = Field(default=UNSET, alias="smsCredits")


class CreditsResponseDict(TypedDict):
    sms_credits: NotRequired[SmsCreditsDict]
