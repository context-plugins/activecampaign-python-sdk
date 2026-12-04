from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_automation import LinksAutomation, LinksAutomationDict


class AutomationAutomationsResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    status: Optional[str] = UNSET
    entered: Optional[str] = UNSET
    exited: Optional[str] = UNSET
    hidden: Optional[str] = UNSET
    entitlements_violation: Optional[str] = UNSET
    source: Optional[str] = UNSET
    description: Optional[str] = UNSET
    exit_on_unsubscribe: Optional[str] = UNSET
    exit_on_conversion: Optional[str] = UNSET
    multientry: Optional[str] = UNSET
    links: Optional[LinksAutomation] = UNSET
    id: Optional[str] = UNSET


class AutomationAutomationsResponseDict(TypedDict):
    name: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    userid: NotRequired[str]
    status: NotRequired[str]
    entered: NotRequired[str]
    exited: NotRequired[str]
    hidden: NotRequired[str]
    entitlements_violation: NotRequired[str]
    source: NotRequired[str]
    description: NotRequired[str]
    exit_on_unsubscribe: NotRequired[str]
    exit_on_conversion: NotRequired[str]
    multientry: NotRequired[str]
    links: NotRequired[LinksAutomationDict]
    id: NotRequired[str]
