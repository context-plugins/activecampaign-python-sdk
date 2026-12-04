from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomationEntryCount(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    status: Optional[str] = UNSET
    hidden: Optional[str] = UNSET
    contact_entry_count: Optional[str] = Field(default=UNSET, alias="contactEntryCount")


class AutomationEntryCountDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    hidden: NotRequired[str]
    contact_entry_count: NotRequired[str]
