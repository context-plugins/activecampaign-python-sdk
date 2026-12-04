from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_response_saved_responses_response import (
    SavedResponseSavedResponsesResponse,
    SavedResponseSavedResponsesResponseDict,
)


class SavedResponsesResponse(SdkBaseModel):
    saved_response: Optional[SavedResponseSavedResponsesResponse] = Field(default=UNSET, alias="savedResponse")


class SavedResponsesResponseDict(TypedDict):
    saved_response: NotRequired[SavedResponseSavedResponsesResponseDict]
