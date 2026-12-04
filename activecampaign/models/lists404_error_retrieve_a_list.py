from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Lists404ErrorRetrieveAList(SdkBaseModel):
    message: Optional[str] = UNSET


class Lists404ErrorRetrieveAListDict(TypedDict):
    message: NotRequired[str]
