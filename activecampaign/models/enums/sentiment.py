from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sentiment(str, Enum):
    """Sentiment of the outcome. Only three values are currently allowed."""

    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    OR_NEGATIVE = "or Negative"

    __str__ = str.__str__


SentimentOrStr: TypeAlias = Annotated[Sentiment | str, open_enum_validator(Sentiment)]
