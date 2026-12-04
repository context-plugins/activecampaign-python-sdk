from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AiBroadcastResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """External identifier to track the request"""


class AiBroadcastResponseDict(TypedDict):
    request_id: NotRequired[str]
