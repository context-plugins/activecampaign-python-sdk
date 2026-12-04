from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsBounceLogs404ErrorRetrieveContactBounceLogs(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsBounceLogs404ErrorRetrieveContactBounceLogsDict(TypedDict):
    message: NotRequired[str]
