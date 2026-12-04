from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsContactLogs404ErrorRetrieveContactLogs(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsContactLogs404ErrorRetrieveContactLogsDict(TypedDict):
    message: NotRequired[str]
