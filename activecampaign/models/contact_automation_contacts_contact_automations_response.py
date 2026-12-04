from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_automation import LinksContactAutomation, LinksContactAutomationDict


class ContactAutomationContactsContactAutomationsResponse(SdkBaseModel):
    contact: Optional[str] = UNSET
    seriesid: Optional[str] = UNSET
    startid: Optional[str] = UNSET
    status: Optional[str] = UNSET
    batchid: Optional[str] = UNSET
    adddate: Optional[str] = UNSET
    remdate: Optional[str] = UNSET
    timespan: Optional[str] = UNSET
    lastblock: Optional[str] = UNSET
    lastlogid: Optional[str] = UNSET
    lastdate: Optional[str] = UNSET
    in_als: Optional[str] = UNSET
    completed_elements: int = Field(default=0, alias="completedElements")
    total_elements: int = Field(default=0, alias="totalElements")
    completed: int = 0
    complete_value: int = Field(default=0, alias="completeValue")
    links: Optional[LinksContactAutomation] = UNSET
    id: Optional[str] = UNSET
    automation: Optional[str] = UNSET


class ContactAutomationContactsContactAutomationsResponseDict(TypedDict):
    contact: NotRequired[str]
    seriesid: NotRequired[str]
    startid: NotRequired[str]
    status: NotRequired[str]
    batchid: NotRequired[str]
    adddate: NotRequired[str]
    remdate: NotRequired[str]
    timespan: NotRequired[str]
    lastblock: NotRequired[str]
    lastlogid: NotRequired[str]
    lastdate: NotRequired[str]
    in_als: NotRequired[str]
    completed_elements: NotRequired[int]
    total_elements: NotRequired[int]
    completed: NotRequired[int]
    complete_value: NotRequired[int]
    links: NotRequired[LinksContactAutomationDict]
    id: NotRequired[str]
    automation: NotRequired[str]
