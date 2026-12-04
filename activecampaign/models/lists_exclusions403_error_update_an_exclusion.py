from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListsExclusions403ErrorUpdateAnExclusion(SdkBaseModel):
    message: Optional[str] = UNSET


class ListsExclusions403ErrorUpdateAnExclusionDict(TypedDict):
    message: NotRequired[str]
