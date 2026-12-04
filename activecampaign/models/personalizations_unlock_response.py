from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonalizationsUnlockResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    message: Optional[str] = UNSET


class PersonalizationsUnlockResponseDict(TypedDict):
    success: NotRequired[bool]
    message: NotRequired[str]
