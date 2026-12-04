from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_with_userid import ListWithUserid, ListWithUseridDict


class ListsResponseRetrieveAList(SdkBaseModel):
    list_: Optional[ListWithUserid] = Field(default=UNSET, alias="list")


class ListsResponseRetrieveAListDict(TypedDict):
    list_: NotRequired[ListWithUseridDict]
