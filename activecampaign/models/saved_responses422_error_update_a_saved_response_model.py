from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavedResponses422ErrorUpdateASavedResponseModel(SdkBaseModel):
    message: Optional[str] = UNSET


class SavedResponses422ErrorUpdateASavedResponseModelDict(TypedDict):
    message: NotRequired[str]
