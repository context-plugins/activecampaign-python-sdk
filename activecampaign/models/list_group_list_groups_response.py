from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_list_group import LinksListGroup, LinksListGroupDict


class ListGroupListGroupsResponse(SdkBaseModel):
    list_: int = Field(default=0, alias="list")
    group: int = 0
    links: Optional[LinksListGroup] = UNSET
    id: Optional[str] = UNSET


class ListGroupListGroupsResponseDict(TypedDict):
    list_: NotRequired[int]
    group: NotRequired[int]
    links: NotRequired[LinksListGroupDict]
    id: NotRequired[str]
