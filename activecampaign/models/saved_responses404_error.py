from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavedResponses404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class SavedResponses404ErrorDict(TypedDict):
    message: NotRequired[str]
