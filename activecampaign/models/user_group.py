from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_user_group import LinksUserGroup, LinksUserGroupDict


class UserGroup(SdkBaseModel):
    userid: Optional[str] = UNSET
    groupid: Optional[str] = UNSET
    links: Optional[LinksUserGroup] = UNSET
    id: Optional[str] = UNSET
    group: Optional[str] = UNSET
    user: Optional[str] = UNSET


class UserGroupDict(TypedDict):
    userid: NotRequired[str]
    groupid: NotRequired[str]
    links: NotRequired[LinksUserGroupDict]
    id: NotRequired[str]
    group: NotRequired[str]
    user: NotRequired[str]
