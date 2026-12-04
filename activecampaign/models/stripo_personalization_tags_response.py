from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry import Entry, EntryDict


class StripoPersonalizationTagsResponse(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    id: Optional[str] = UNSET
    category: Optional[str] = UNSET
    entries: Optional[list[Entry]] = UNSET


class StripoPersonalizationTagsResponseDict(TypedDict):
    type_: NotRequired[str]
    id: NotRequired[str]
    category: NotRequired[str]
    entries: NotRequired[list[EntryDict]]
