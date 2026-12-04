from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListsExclusions403Error(SdkBaseModel):
    message: Optional[str] = UNSET


class ListsExclusions403ErrorDict(TypedDict):
    message: NotRequired[str]
