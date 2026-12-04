from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMembers403ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class GroupMembers403ErrorModelDict(TypedDict):
    message: NotRequired[str]
