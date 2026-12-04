from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.disabled import DisabledOrStr
from .enums.sentiment import SentimentOrStr


class TaskOutccomesRequest(SdkBaseModel):
    title: str
    """Task outcome's title. The title should be unique among task outcomes."""

    sentiment: SentimentOrStr
    """Sentiment of the outcome. Only three values are currently allowed."""

    disabled: Optional[DisabledOrStr] = UNSET
    """1 is for disabled and 0 is for active outcome."""


class TaskOutccomesRequestDict(TypedDict):
    title: str
    sentiment: SentimentOrStr
    disabled: NotRequired[DisabledOrStr]
