from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Webhook(SdkBaseModel):
    name: str
    """A name (or label) to give this webhook."""

    url: str
    """The URL where the webhook will send the POST request when the event occurs. Note that for https endpoints, we
    only can send webhooks on port 443, the default https port."""

    events: list[str]
    """The `event(s) <#section-events>`__ that will trigger the webhook to fire."""

    sources: list[str]
    """The `source(s) <#section-sources>`__ causing an event to occur."""

    listid: Optional[int] = UNSET
    """The id of a list associated with an event. If set, only events happening on this list id will trigger the
    webhook. This parameter has no effect on the following webhook events: "subscriber_note", "contact_tag_added",
    "contact_tag_removed", "contact_task_add", "list_add", "sms_sent", "sms_reply", "sms_unsub", "deal_add",
    "deal_update", "deal_note_add", "deal_pipeline_add", "deal_stage_add", "deal_task_add", "deal_tasktype_add",
    "deal_task_complete", "account_add", "account_update", "account_contact_add", "account_contact_update","""


class WebhookDict(TypedDict):
    name: str
    url: str
    events: list[str]
    sources: list[str]
    listid: NotRequired[int]
