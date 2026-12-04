from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_response_saved_responses_response_update_a_saved_response import (
    SavedResponseSavedResponsesResponseUpdateASavedResponse,
    SavedResponseSavedResponsesResponseUpdateASavedResponseDict,
)


class SavedResponsesResponseUpdateASavedResponse(SdkBaseModel):
    saved_response: Optional[SavedResponseSavedResponsesResponseUpdateASavedResponse] = Field(
        default=UNSET, alias="savedResponse"
    )


class SavedResponsesResponseUpdateASavedResponseDict(TypedDict):
    saved_response: NotRequired[SavedResponseSavedResponsesResponseUpdateASavedResponseDict]
