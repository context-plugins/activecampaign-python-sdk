from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_webhooks_response import WebhookWebhooksResponse, WebhookWebhooksResponseDict


class WebhooksResponse(SdkBaseModel):
    webhook: Optional[WebhookWebhooksResponse] = UNSET


class WebhooksResponseDict(TypedDict):
    webhook: NotRequired[WebhookWebhooksResponseDict]
