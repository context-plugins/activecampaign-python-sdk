from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_group import LinksGroup, LinksGroupDict


class GroupGroupsResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    p_admin: int = 0
    links: Optional[LinksGroup] = UNSET
    id: Optional[str] = UNSET


class GroupGroupsResponseDict(TypedDict):
    title: NotRequired[str]
    p_admin: NotRequired[int]
    links: NotRequired[LinksGroupDict]
    id: NotRequired[str]
