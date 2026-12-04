from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsPlusAppend404ErrorRetrieveContactPlusAppend(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsPlusAppend404ErrorRetrieveContactPlusAppendDict(TypedDict):
    message: NotRequired[str]
