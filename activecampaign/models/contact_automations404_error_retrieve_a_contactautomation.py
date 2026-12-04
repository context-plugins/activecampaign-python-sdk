from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactAutomations404ErrorRetrieveAContactautomation(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactAutomations404ErrorRetrieveAContactautomationDict(TypedDict):
    message: NotRequired[str]
