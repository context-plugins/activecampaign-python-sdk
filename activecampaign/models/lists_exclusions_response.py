from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListsExclusionsResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    match_phrase: Optional[str] = Field(default=UNSET, alias="matchPhrase")
    match_type: Optional[str] = Field(default=UNSET, alias="matchType")
    channel: Optional[str] = UNSET
    hidden: bool = True
    lists: Optional[list[str]] = UNSET


class ListsExclusionsResponseDict(TypedDict):
    id: NotRequired[str]
    match_phrase: NotRequired[str]
    match_type: NotRequired[str]
    channel: NotRequired[str]
    hidden: NotRequired[bool]
    lists: NotRequired[list[str]]
