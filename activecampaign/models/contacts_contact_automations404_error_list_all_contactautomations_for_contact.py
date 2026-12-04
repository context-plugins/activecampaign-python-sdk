from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsContactAutomations404ErrorListAllContactautomationsForContact(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsContactAutomations404ErrorListAllContactautomationsForContactDict(TypedDict):
    message: NotRequired[str]
