from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksUserGroup(SdkBaseModel):
    group: Optional[str] = UNSET
    user: Optional[str] = UNSET


class LinksUserGroupDict(TypedDict):
    group: NotRequired[str]
    user: NotRequired[str]
