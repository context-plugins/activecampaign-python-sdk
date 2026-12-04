from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_entry_count import AutomationEntryCount, AutomationEntryCountDict


class ContactsAutomationEntryCountsResponse(SdkBaseModel):
    automation_entry_counts: Optional[list[AutomationEntryCount]] = Field(default=UNSET, alias="automationEntryCounts")


class ContactsAutomationEntryCountsResponseDict(TypedDict):
    automation_entry_counts: NotRequired[list[AutomationEntryCountDict]]
