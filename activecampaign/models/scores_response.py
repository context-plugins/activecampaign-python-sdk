from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .score import Score, ScoreDict


class ScoresResponse(SdkBaseModel):
    score: Optional[Score] = UNSET


class ScoresResponseDict(TypedDict):
    score: NotRequired[ScoreDict]
