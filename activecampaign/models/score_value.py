from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_score_value import LinksScoreValue, LinksScoreValueDict


class ScoreValue(SdkBaseModel):
    score: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    deal: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    score_value: Optional[str] = Field(default=UNSET, alias="scoreValue")
    links: Optional[LinksScoreValue] = UNSET
    id: Optional[str] = UNSET


class ScoreValueDict(TypedDict):
    score: NotRequired[str]
    contact: NotRequired[str]
    deal: NotRequired[Any]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    score_value: NotRequired[str]
    links: NotRequired[LinksScoreValueDict]
    id: NotRequired[str]
