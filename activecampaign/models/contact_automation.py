from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_automation import LinksWithAutomation, LinksWithAutomationDict


class ContactAutomation(SdkBaseModel):
    contact: Optional[str] = UNSET
    seriesid: Optional[str] = UNSET
    startid: Optional[str] = UNSET
    status: Optional[str] = UNSET
    adddate: Optional[str] = UNSET
    remdate: Optional[Any] = UNSET
    timespan: Optional[Any] = UNSET
    lastblock: Optional[str] = UNSET
    lastdate: Optional[str] = UNSET
    completed_elements: Optional[str] = Field(default=UNSET, alias="completedElements")
    total_elements: Optional[str] = Field(default=UNSET, alias="totalElements")
    completed: int = 0
    complete_value: int = Field(default=0, alias="completeValue")
    links: Optional[LinksWithAutomation] = UNSET
    id: Optional[str] = UNSET
    automation: Optional[str] = UNSET


class ContactAutomationDict(TypedDict):
    contact: NotRequired[str]
    seriesid: NotRequired[str]
    startid: NotRequired[str]
    status: NotRequired[str]
    adddate: NotRequired[str]
    remdate: NotRequired[Any]
    timespan: NotRequired[Any]
    lastblock: NotRequired[str]
    lastdate: NotRequired[str]
    completed_elements: NotRequired[str]
    total_elements: NotRequired[str]
    completed: NotRequired[int]
    complete_value: NotRequired[int]
    links: NotRequired[LinksWithAutomationDict]
    id: NotRequired[str]
    automation: NotRequired[str]
