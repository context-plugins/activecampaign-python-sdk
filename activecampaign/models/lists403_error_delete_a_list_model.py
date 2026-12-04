from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Lists403ErrorDeleteAListModel(SdkBaseModel):
    message: Optional[str] = UNSET


class Lists403ErrorDeleteAListModelDict(TypedDict):
    message: NotRequired[str]
