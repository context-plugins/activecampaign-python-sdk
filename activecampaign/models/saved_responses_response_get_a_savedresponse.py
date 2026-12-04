from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_response_with_ldate import SavedResponseWithLdate, SavedResponseWithLdateDict


class SavedResponsesResponseGetASavedresponse(SdkBaseModel):
    saved_response: Optional[SavedResponseWithLdate] = Field(default=UNSET, alias="savedResponse")


class SavedResponsesResponseGetASavedresponseDict(TypedDict):
    saved_response: NotRequired[SavedResponseWithLdateDict]
