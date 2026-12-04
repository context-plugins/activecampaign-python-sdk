from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavedResponses404ErrorRetrieveASavedresponse(SdkBaseModel):
    message: Optional[str] = UNSET


class SavedResponses404ErrorRetrieveASavedresponseDict(TypedDict):
    message: NotRequired[str]
