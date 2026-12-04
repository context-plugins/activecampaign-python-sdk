from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookWebhooksRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name (or label) to give the webhook."""

    url: Optional[str] = UNSET
    """The URL where the webhook will send the POST request when the event occurs."""

    events: Optional[list[str]] = UNSET
    """The The `event(s) <#section-events>`__ that will trigger the webhook to fire. that will trigger the webhook to
    fire."""

    sources: Optional[list[str]] = UNSET
    """The `source(s) <#section-sources>`__ causing an event to occur."""

    listid: Optional[int] = UNSET
    """The id of a list associated with an event (required for some events)."""


class WebhookWebhooksRequestDict(TypedDict):
    name: NotRequired[str]
    url: NotRequired[str]
    events: NotRequired[list[str]]
    sources: NotRequired[list[str]]
    listid: NotRequired[int]
