from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavedResponses422ErrorUpdateASavedResponse(SdkBaseModel):
    message: Optional[str] = UNSET


class SavedResponses422ErrorUpdateASavedResponseDict(TypedDict):
    message: NotRequired[str]
