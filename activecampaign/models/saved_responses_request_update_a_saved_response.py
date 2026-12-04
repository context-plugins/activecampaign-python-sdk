from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_response_saved_responses_request import (
    SavedResponseSavedResponsesRequest,
    SavedResponseSavedResponsesRequestDict,
)


class SavedResponsesRequestUpdateASavedResponse(SdkBaseModel):
    saved_response: Optional[SavedResponseSavedResponsesRequest] = Field(default=UNSET, alias="savedResponse")


class SavedResponsesRequestUpdateASavedResponseDict(TypedDict):
    saved_response: NotRequired[SavedResponseSavedResponsesRequestDict]
