from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source import Source, SourceDict


class ErrorStripoConfig422Error(SdkBaseModel):
    status: int = 0
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    source: Optional[Source] = UNSET


class ErrorStripoConfig422ErrorDict(TypedDict):
    status: NotRequired[int]
    title: NotRequired[str]
    detail: NotRequired[str]
    source: NotRequired[SourceDict]
