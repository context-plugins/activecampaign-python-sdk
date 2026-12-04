from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMembers404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class GroupMembers404ErrorDict(TypedDict):
    message: NotRequired[str]
