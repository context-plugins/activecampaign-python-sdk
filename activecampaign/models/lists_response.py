from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_lists_response import ListListsResponse, ListListsResponseDict


class ListsResponse(SdkBaseModel):
    list_: Optional[ListListsResponse] = Field(default=UNSET, alias="list")


class ListsResponseDict(TypedDict):
    list_: NotRequired[ListListsResponseDict]
