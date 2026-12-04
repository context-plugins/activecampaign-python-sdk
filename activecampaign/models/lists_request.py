from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_model import ListModel, ListModelDict


class ListsRequest(SdkBaseModel):
    list_: Optional[ListModel] = Field(default=UNSET, alias="list")


class ListsRequestDict(TypedDict):
    list_: NotRequired[ListModelDict]
