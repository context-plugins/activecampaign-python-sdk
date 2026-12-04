from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .score_value import ScoreValue, ScoreValueDict


class ContactsScoreValuesResponse(SdkBaseModel):
    score_values: Optional[list[ScoreValue]] = Field(default=UNSET, alias="scoreValues")


class ContactsScoreValuesResponseDict(TypedDict):
    score_values: NotRequired[list[ScoreValueDict]]
