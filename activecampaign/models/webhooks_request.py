from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook import Webhook, WebhookDict


class WebhooksRequest(SdkBaseModel):
    webhook: Optional[Webhook] = UNSET


class WebhooksRequestDict(TypedDict):
    webhook: NotRequired[WebhookDict]
