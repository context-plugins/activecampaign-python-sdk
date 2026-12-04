from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sentiment_tasktype_outcome_rels_request import SentimentTasktypeOutcomeRelsRequestOrStr


class TasktypeOutcomeRelsRequest(SdkBaseModel):
    title: str
    """Title of the outcome"""

    sentiment: SentimentTasktypeOutcomeRelsRequestOrStr
    """Sentiment of the outcome"""


class TasktypeOutcomeRelsRequestDict(TypedDict):
    title: str
    sentiment: SentimentTasktypeOutcomeRelsRequestOrStr
