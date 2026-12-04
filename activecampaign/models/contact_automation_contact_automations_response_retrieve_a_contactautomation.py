from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_automation import LinksWithAutomation, LinksWithAutomationDict


class ContactAutomationContactAutomationsResponseRetrieveAContactautomation(SdkBaseModel):
    contact: Optional[str] = UNSET
    seriesid: Optional[str] = UNSET
    startid: Optional[str] = UNSET
    status: Optional[str] = UNSET
    batchid: Optional[Any] = UNSET
    adddate: Optional[str] = UNSET
    remdate: Optional[str] = UNSET
    timespan: Optional[str] = UNSET
    lastblock: Optional[str] = UNSET
    lastlogid: Optional[str] = UNSET
    lastdate: Optional[str] = UNSET
    completed_elements: Optional[str] = Field(default=UNSET, alias="completedElements")
    total_elements: Optional[str] = Field(default=UNSET, alias="totalElements")
    completed: int = 0
    complete_value: int = Field(default=0, alias="completeValue")
    links: Optional[LinksWithAutomation] = UNSET
    id: Optional[str] = UNSET
    automation: Optional[str] = UNSET


class ContactAutomationContactAutomationsResponseRetrieveAContactautomationDict(TypedDict):
    contact: NotRequired[str]
    seriesid: NotRequired[str]
    startid: NotRequired[str]
    status: NotRequired[str]
    batchid: NotRequired[Any]
    adddate: NotRequired[str]
    remdate: NotRequired[str]
    timespan: NotRequired[str]
    lastblock: NotRequired[str]
    lastlogid: NotRequired[str]
    lastdate: NotRequired[str]
    completed_elements: NotRequired[str]
    total_elements: NotRequired[str]
    completed: NotRequired[int]
    complete_value: NotRequired[int]
    links: NotRequired[LinksWithAutomationDict]
    id: NotRequired[str]
    automation: NotRequired[str]
