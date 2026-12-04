from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookWebhooksResponse(SdkBaseModel):
    cdate: Optional[str] = UNSET
    listid: Optional[str] = UNSET
    name: Optional[str] = UNSET
    url: Optional[str] = UNSET
    events: Optional[list[str]] = UNSET
    sources: Optional[list[str]] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class WebhookWebhooksResponseDict(TypedDict):
    cdate: NotRequired[str]
    listid: NotRequired[str]
    name: NotRequired[str]
    url: NotRequired[str]
    events: NotRequired[list[str]]
    sources: NotRequired[list[str]]
    links: NotRequired[list[Any]]
    id: NotRequired[str]
