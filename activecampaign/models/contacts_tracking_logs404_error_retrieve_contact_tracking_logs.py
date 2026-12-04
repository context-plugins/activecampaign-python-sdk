from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsTrackingLogs404ErrorRetrieveContactTrackingLogsDict(TypedDict):
    message: NotRequired[str]
