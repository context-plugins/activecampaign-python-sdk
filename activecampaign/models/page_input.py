from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PageInput(SdkBaseModel):
    segmentid: Optional[Any] = UNSET
    formid: int = 0
    listid: int = 0
    tagid: int = 0
    limit: int = 0
    offset: int = 0
    search: Optional[Any] = UNSET
    sort: Optional[Any] = UNSET
    seriesid: int = 0
    waitid: int = 0
    status: int = 0
    force_query: int = Field(default=0, alias="forceQuery")
    cacheid: Optional[str] = UNSET


class PageInputDict(TypedDict):
    segmentid: NotRequired[Any]
    formid: NotRequired[int]
    listid: NotRequired[int]
    tagid: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
    search: NotRequired[Any]
    sort: NotRequired[Any]
    seriesid: NotRequired[int]
    waitid: NotRequired[int]
    status: NotRequired[int]
    force_query: NotRequired[int]
    cacheid: NotRequired[str]
