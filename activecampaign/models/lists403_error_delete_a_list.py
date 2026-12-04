from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Lists403ErrorDeleteAList(SdkBaseModel):
    message: Optional[str] = UNSET


class Lists403ErrorDeleteAListDict(TypedDict):
    message: NotRequired[str]
