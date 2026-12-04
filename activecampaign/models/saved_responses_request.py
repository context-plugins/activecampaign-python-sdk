from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_response import SavedResponse, SavedResponseDict


class SavedResponsesRequest(SdkBaseModel):
    saved_response: Optional[SavedResponse] = Field(default=UNSET, alias="savedResponse")


class SavedResponsesRequestDict(TypedDict):
    saved_response: NotRequired[SavedResponseDict]
