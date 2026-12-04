from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsContactLogsResponse(SdkBaseModel):
    contact_logs: Optional[list[Any]] = Field(default=UNSET, alias="contactLogs")


class ContactsContactLogsResponseDict(TypedDict):
    contact_logs: NotRequired[list[Any]]
