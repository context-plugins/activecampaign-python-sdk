from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SentimentTasktypeOutcomeRelsRequest(str, Enum):
    """Sentiment of the outcome"""

    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"

    __str__ = str.__str__


SentimentTasktypeOutcomeRelsRequestOrStr: TypeAlias = Annotated[
    SentimentTasktypeOutcomeRelsRequest | str, open_enum_validator(SentimentTasktypeOutcomeRelsRequest)
]
