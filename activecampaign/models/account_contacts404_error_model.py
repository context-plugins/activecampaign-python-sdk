from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountContacts404ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class AccountContacts404ErrorModelDict(TypedDict):
    message: NotRequired[str]
