from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Campaign400Error(SdkBaseModel):
    errors: Optional[list[str]] = UNSET


class Campaign400ErrorDict(TypedDict):
    errors: NotRequired[list[str]]
