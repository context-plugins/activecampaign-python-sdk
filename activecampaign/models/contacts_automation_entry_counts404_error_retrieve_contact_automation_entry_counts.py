from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCountsDict(TypedDict):
    message: NotRequired[str]
