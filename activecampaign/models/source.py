from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Source(SdkBaseModel):
    pointer: Optional[str] = UNSET


class SourceDict(TypedDict):
    pointer: NotRequired[str]
