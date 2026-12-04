from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_group_list_groups_response import ListGroupListGroupsResponse, ListGroupListGroupsResponseDict


class ListGroupsResponse(SdkBaseModel):
    list_group: Optional[ListGroupListGroupsResponse] = Field(default=UNSET, alias="listGroup")


class ListGroupsResponseDict(TypedDict):
    list_group: NotRequired[ListGroupListGroupsResponseDict]
