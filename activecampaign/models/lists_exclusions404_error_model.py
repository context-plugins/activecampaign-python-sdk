from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListsExclusions404ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class ListsExclusions404ErrorModelDict(TypedDict):
    message: NotRequired[str]
