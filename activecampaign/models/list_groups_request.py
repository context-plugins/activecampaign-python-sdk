from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_group import ListGroup, ListGroupDict


class ListGroupsRequest(SdkBaseModel):
    list_group: Optional[ListGroup] = Field(default=UNSET, alias="listGroup")


class ListGroupsRequestDict(TypedDict):
    list_group: NotRequired[ListGroupDict]
