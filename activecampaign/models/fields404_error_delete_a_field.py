from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Fields404ErrorDeleteAField(SdkBaseModel):
    message: Optional[str] = UNSET


class Fields404ErrorDeleteAFieldDict(TypedDict):
    message: NotRequired[str]
