from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsFieldValues404ErrorRetrieveContactFieldValues(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsFieldValues404ErrorRetrieveContactFieldValuesDict(TypedDict):
    message: NotRequired[str]
