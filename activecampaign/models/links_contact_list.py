from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContactList(SdkBaseModel):
    automation: Optional[str] = UNSET
    list_: Optional[str] = Field(default=UNSET, alias="list")
    contact: Optional[str] = UNSET
    form: Optional[str] = UNSET
    autosync_log: Optional[str] = Field(default=UNSET, alias="autosyncLog")
    campaign: Optional[str] = UNSET
    unsubscribe_automation: Optional[str] = Field(default=UNSET, alias="unsubscribeAutomation")
    message: Optional[str] = UNSET


class LinksContactListDict(TypedDict):
    automation: NotRequired[str]
    list_: NotRequired[str]
    contact: NotRequired[str]
    form: NotRequired[str]
    autosync_log: NotRequired[str]
    campaign: NotRequired[str]
    unsubscribe_automation: NotRequired[str]
    message: NotRequired[str]
