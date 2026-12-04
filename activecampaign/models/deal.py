from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal import LinksDeal, LinksDealDict


class Deal(SdkBaseModel):
    owner: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    organization: Optional[Any] = UNSET
    group: Optional[Any] = UNSET
    title: Optional[str] = UNSET
    nexttaskid: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    status: Optional[str] = UNSET
    links: Optional[LinksDeal] = UNSET
    id: Optional[str] = UNSET
    next_task: Optional[Any] = Field(default=UNSET, alias="nextTask")


class DealDict(TypedDict):
    owner: NotRequired[str]
    contact: NotRequired[str]
    organization: NotRequired[Any]
    group: NotRequired[Any]
    title: NotRequired[str]
    nexttaskid: NotRequired[str]
    currency: NotRequired[str]
    status: NotRequired[str]
    links: NotRequired[LinksDealDict]
    id: NotRequired[str]
    next_task: NotRequired[Any]
