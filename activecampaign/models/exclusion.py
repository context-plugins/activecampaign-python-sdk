from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Exclusion(SdkBaseModel):
    id: Optional[str] = UNSET
    match_phrase: Optional[str] = Field(default=UNSET, alias="matchPhrase")
    match_type: Optional[str] = Field(default=UNSET, alias="matchType")
    channel: Optional[str] = UNSET
    hidden: bool = True
    lists: Optional[list[Any]] = UNSET


class ExclusionDict(TypedDict):
    id: NotRequired[str]
    match_phrase: NotRequired[str]
    match_type: NotRequired[str]
    channel: NotRequired[str]
    hidden: NotRequired[bool]
    lists: NotRequired[list[Any]]
