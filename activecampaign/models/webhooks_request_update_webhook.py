from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_webhooks_request import WebhookWebhooksRequest, WebhookWebhooksRequestDict


class WebhooksRequestUpdateWebhook(SdkBaseModel):
    webhook: Optional[WebhookWebhooksRequest] = UNSET


class WebhooksRequestUpdateWebhookDict(TypedDict):
    webhook: NotRequired[WebhookWebhooksRequestDict]
